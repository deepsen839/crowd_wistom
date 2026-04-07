from twilio.rest import Client
import os

ACCOUNT_SID = os.getenv("TWILIO_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
FROM_NUMBER = os.getenv("TWILIO_PHONE")

client = Client(ACCOUNT_SID, AUTH_TOKEN)

def run(name: str, phone: str, debt: str):
    message = f"Hello {name}, your pending debt is {debt}"

    call = client.calls.create(
        twiml=f'<Response><Say>{message}</Say></Response>',
        to=phone,
        from_=FROM_NUMBER
    )

    return {"call_sid": call.sid}