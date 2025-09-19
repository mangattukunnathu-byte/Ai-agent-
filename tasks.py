tasks = []

def add_task(task: str):
    # user likely sends "add task buy milk"
    cleaned = task.lower().replace("add task", "").strip()
    tasks.append(cleaned if cleaned else "Untitled task")

def list_tasks():
    return tasks if tasks else "No tasks yet."
