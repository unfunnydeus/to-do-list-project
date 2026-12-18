"""Тест привязки горячих клавиш к полям ввода и списку задач."""

from unittest.mock import Mock

from hotkey import setup_hotkeys


def test_setup_hotkeys():
    app = Mock()

    setup_hotkeys(app)

    app.text_entry.bind.assert_called_once_with("<Return>", app.add_task)
    app.deadline_entry.bind.assert_called_once_with("<Return>", app.add_task)
    app.task_listbox.bind.assert_any_call("<BackSpace>", app.delete_task)
    app.task_listbox.bind.assert_any_call("<space>", app.mark_done)
