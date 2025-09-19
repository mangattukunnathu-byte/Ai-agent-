import re

def detect_intent(message: str):
    msg = message.lower().strip()

    # Weather
    if "weather" in msg:
        match = re.search(r"weather in ([a-zA-Z\s]+)", msg)
        if match:
            return "weather", match.group(1).strip()
        return "weather", None

    # Tasks
    if "add task" in msg:
        return "add_task", None
    if "list tasks" in msg:
        return "list_tasks", None

    # Calendar
    if "add event" in msg:
        return "add_event", None
    if "list events" in msg or "show calendar" in msg:
        return "list_events", None

    # Otherwise → small talk
    return "chat", message
