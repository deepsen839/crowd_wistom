from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.redis_client import r
from app.tasks import call_debtor
from app.celery_app import celery
from celery.result import AsyncResult
from hermes.chat_agent import handle_whatsapp
from fastapi import Request
app = FastAPI(title="Debt Collection API")

# -------------------------------
# ✅ CORS (VERY IMPORTANT)
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change to ["http://localhost:3000"] in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# 🟢 HEALTH CHECK
# -------------------------------
@app.get("/")
def root():
    return {"status": "API running"}

# -------------------------------
# 📊 STATS ENDPOINT (Dashboard)
# -------------------------------
@app.get("/stats")
def get_stats():
    try:
        queued = r.llen("celery")  # queue size
    except:
        queued = 0

    return {
        "queued": queued,
        "success": int(r.get("success_count") or 0),
        "failed": int(r.get("failed_count") or 0),
        "status": "running"
    }

# -------------------------------
# 🚀 TRIGGER CALL (Manual)
# -------------------------------
@app.post("/trigger")
def trigger_call(name: str, phone: str, debt: str):
    task = call_debtor.delay(name, phone, debt)

    return {
        "message": "Task submitted",
        "task_id": task.id
    }

# -------------------------------
# 🔍 TASK STATUS (Optional)
# -------------------------------
@app.get("/task/{task_id}")
def get_task_status(task_id: str):

    result = AsyncResult(task_id, app=celery)
    return {
        "task_id": task_id,
        "status": result.status,
        "result": str(result.result)
    }
# -------------------------------
# 🔄 RESET METRICS (Optional)
# -------------------------------
@app.post("/reset")
def reset_metrics():
    r.set("success_count", 0)
    r.set("failed_count", 0)

    return {"message": "Metrics reset"}

@app.post("/whatsapp")
async def whatsapp_webhook(request: Request):
    try:
        data = await request.json()

        message = data.get("Body")
        phone = data.get("From")

        if not message:
            return {"error": "No message provided"}

        response = handle_whatsapp(message, phone)

        return {
            "reply": response,
            "phone": phone
        }

    except Exception as e:
        return {"error": str(e)}