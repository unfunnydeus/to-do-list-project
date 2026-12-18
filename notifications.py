from datetime import datetime
from tkinter import messagebox

def check_deadlines(app):
    today = datetime.now().date()
    messages = []

    for task in app.tasks:
        if task["Done"] or not task.get("deadline"):
            continue

        try:
            deadline = datetime.strptime(task["deadline"], "%d.%m.%Y").date()
        except (ValueError, TypeError):
            continue

        days_left = (deadline - today).days

        key = (task["task"], task["deadline"], today)

        if key in app.notified_deadlines:
            continue

        if days_left < 0:
            message = f"Дедлайн просрочен: {task['task']}"
        elif days_left == 0:
            message = f"Дедлайн сегодня: {task['task']}"
        elif days_left == 1:
            message = f"Дедлайн завтра: {task['task']}"
        else:
            continue

        messages.append(message)
        app.notified_deadlines.add(key)

    if messages:
        messagebox.showwarning(
            "Дедлайны",
            "\n".join(messages),
            parent=app.root
        )

    app.root.after(60000, check_deadlines, app)