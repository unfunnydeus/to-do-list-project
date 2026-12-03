def setup_hotkeys(app):
    app.text_entry.bind("<Return>", app.add_task)
    app.deadline_entry.bind("<Return>", app.add_task)
    app.task_listbox.bind("<BackSpace>", app.delete_task)
    app.task_listbox.bind("<space>", app.mark_done)