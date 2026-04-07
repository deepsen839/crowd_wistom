from app.celery_app import celery   # ✅ ADD THIS
from app.redis_client import r
import json
from datetime import datetime

@celery.task(bind=True)
def call_debtor(self, name, phone, debt):
    try:
        print(f"Calling {name} at {phone} for debt {debt}")

        result = {
            "name": name,
            "phone": phone,
            "debt": debt,
            "status": "success",
            "time": str(datetime.now())
        }

        r.incr("success_count")
        r.lpush("call_history", json.dumps(result))

        return result

    except Exception as e:
        r.incr("failed_count")
        raise e