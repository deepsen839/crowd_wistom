retry_queue = []

def run(name, phone, debt):
    """Add failed calls to retry queue"""
    retry_queue.append({
        "name": name,
        "phone": phone,
        "debt": debt
    })

    return {"status": "queued"}