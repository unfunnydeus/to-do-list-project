"""Горячие клавиши для работы с задачами.

В полях ввода клавиша Enter добавляет задачу. В списке задач Backspace
удаляет выбранную задачу, а пробел отмечает её как выполненную.
"""

def setup_hotkeys(app):
    app.text_entry.bind("<Return>", app.add_task)
    app.deadline_entry.bind("<Return>", app.add_task)
    app.task_listbox.bind("<BackSpace>", app.delete_task)
    app.task_listbox.bind("<space>", app.mark_done)