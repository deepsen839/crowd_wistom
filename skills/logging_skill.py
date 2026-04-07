import requests
import os

AIRTABLE_API_KEY = os.getenv("AIRTABLE_API_KEY")
BASE_ID = os.getenv("AIRTABLE_BASE_ID")

def run(name, phone, status, notes):
    """Log call result to Airtable"""

    url = f"https://api.airtable.com/v0/{BASE_ID}/logs"

    headers = {
        "Authorization": f"Bearer {AIRTABLE_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "fields": {
            "name": name,
            "phone": phone,
            "status": status,
            "notes": notes
        }
    }

    return requests.post(url, json=data, headers=headers).json()