import sys
sys.path.insert(0, "/workspace")

from skills.airtable_skill import run as fetch_data
from skills.trigger_call import run as trigger_call
from skills.holiday_check import run as check_holiday

from hermes.brain import should_call_llm

from datetime import datetime
import json
import re


def parse_llm_json(text):
    try:
        return json.loads(text)
    except:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            return json.loads(match.group())
        return {"call": False, "reason": "parse_error"}


def run_agent():
    print("🤖 Hermes Groq Agent Running...")

    data = fetch_data()

    # ✅ cache holiday
    holiday_info = check_holiday()
    is_holiday = holiday_info.get("is_holiday")

    for debtor in data:
        now = datetime.now()

        # -------------------------
        # HARD RULES (fast filters)
        # -------------------------
        if now.weekday() >= 5:
            print("⏳ Weekend skip")
            continue

        if is_holiday:
            print("🎉 Holiday skip")
            continue

        if now.hour < 9 or now.hour > 18:
            print("🌙 Outside working hours")
            continue

        # -------------------------
        # LLM decision
        # -------------------------
        context = {
            "time": str(now),
            "is_weekend": False,
            "is_holiday": is_holiday,
        }

        decision_raw = should_call_llm(debtor, context)
        decision = parse_llm_json(decision_raw)

        print(f"🧠 Decision: {decision}")

        if decision.get("call"):
            print(f"📞 Calling {debtor['name']}")

            result = trigger_call(
                debtor["name"],
                debtor["phone"],
                str(debtor["debt"]),
            )

            print(result)


if __name__ == "__main__":
    run_agent()