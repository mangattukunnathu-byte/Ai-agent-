events = []

def add_event(event: str):
    # expected: "add event Meeting tomorrow at 10am"
    cleaned = event.lower().replace("add event", "").strip()
    if not cleaned:
        return "Please describe the event you want to add (e.g. add event Dentist on Friday at 3pm)."
    events.append(cleaned)
    return f"📅 Event '{cleaned}' added to calendar!"

def list_events():
    if not events:
        return "No events scheduled yet."
    return "📅 Your events: " + " | ".join(events)
