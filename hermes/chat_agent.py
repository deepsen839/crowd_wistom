from hermes.brain import process_message

def handle_whatsapp(message, phone):
    response = process_message(message)

    return {
        "phone": phone,
        "reply": response
    }