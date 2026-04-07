from datetime import datetime

def run(holidays):
    now = datetime.now()

    if now.weekday() >= 5:
        return {"call": False, "reason": "Weekend"}

    today = now.strftime("%Y-%m-%d")

    for h in holidays:
        if h.get("date") == today:
            return {"call": False, "reason": "Holiday"}

    if 9 <= now.hour <= 18:
        return {"call": True}

    return {"call": False, "reason": "Outside hours"}