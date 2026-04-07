def is_debt_related(message: str) -> bool:
    message = message.lower()

    keywords = [
        "debt", "payment", "pay", "paid",
        "due", "loan", "amount",
        "emi", "repay", "outstanding",
        "installment", "settle", "clear dues"
    ]

    return any(k in message for k in keywords)
def reject_response():
    return "I can only assist with debt-related queries."
