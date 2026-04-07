import requests
import os
from datetime import datetime

APIFY_TOKEN = os.getenv("APIFY_API_TOKEN")

def run():
    today = datetime.now().strftime("%Y-%m-%d")

    url = f"https://api.apify.com/v2/actor-tasks/get-holidays/run-sync-get-dataset-items?token={APIFY_TOKEN}"

    response = requests.get(url).json()

    for holiday in response:
        # adjust keys depending on dataset
        date = holiday.get("date") or holiday.get("startDate")

        if date == today:
            return {
                "is_holiday": True,
                "name": holiday.get("name", "Holiday")
            }

    return {"is_holiday": False}