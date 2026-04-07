import requests
import os

ELEVEN_API_KEY = os.getenv("ELEVENLABS_API_KEY")
YOUR_VOICE_ID = os.getenv("YOUR_VOICE_ID")
def run(text: str):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{YOUR_VOICE_ID}"

    headers = {
        "xi-api-key": ELEVEN_API_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": "eleven_monolingual_v1"
    }

    response = requests.post(url, json=data, headers=headers)

    return response.content  # audio file