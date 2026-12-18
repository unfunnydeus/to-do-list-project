"""Тесты работы со списком задач без открытия окна Tkinter.

Проверяются разбор дат, добавление, выбор, выполнение и удаление задач,
подтверждение очистки списка и отображение задач в списке.
"""

from unittest.mock import Mock

import pytest

import to_do_list
from to_do_list import ToDoList


@pytest.fixture
def task_app(monkeypatch):
    # Создаём объект без __init__, чтобы не открывать окно Tkinter.
    app = ToDoList.__new__(ToDoList)
    app.tasks = []
    app.text_entry = Mock()
    app.deadline_entry = Mock()
    app.task_listbox = Mock()
    app.info_label = Mock()
    app.text_entry.get.return_value = "Сделать лабу"
    app.deadline_entry.get.return_value = ""
    app.task_listbox.curselection.return_value = (0,)
    monkeypatch.setattr(to_do_list, "save_tasks", Mock())
    monkeypatch.setattr(to_do_list, "messagebox", Mock())
    return app


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("1.2.26", "01.02.2026"),
        ("01/02/2026", "01.02.2026"),
        ("2026-02-01", "01.02.2026"),
        ("01.01.0099", "01.01.0099"),
    ],
)
def test_parse_deadline_formats(task_app, text, expected):
    assert task_app.parse_deadline(text) == expected


def test_parse_empty_deadline(task_app):
    assert task_app.parse_deadline("  ") is None


def test_parse_impossible_deadline(task_app):
    assert task_app.parse_deadline("31.02.2026") is False
    to_do_list.messagebox.showerror.assert_called_once()


def test_add_task(task_app):
    task_app.text_entry.get.return_value = "  Сделать лабу  "
    task_app.deadline_entry.get.return_value = "18.12.2026"

    task_app.add_task()

    assert task_app.tasks == [
        {"task": "Сделать лабу", "Done": False, "deadline": "18.12.2026"}
    ]
    to_do_list.save_tasks.assert_called_once_with(task_app.tasks)
    task_app.text_entry.delete.assert_called_once()


@pytest.mark.parametrize(
    ("name", "deadline"),
    [("  ", ""), ("Сделать лабу", "31.02.2026")],
)
def test_add_task_rejects_bad_input(task_app, name, deadline):
    task_app.text_entry.get.return_value = name
    task_app.deadline_entry.get.return_value = deadline

    task_app.add_task()

    assert task_app.tasks == []
    to_do_list.save_tasks.assert_not_called()


def test_get_selected_index(task_app):
    task_app.task_listbox.curselection.return_value = (1,)

    assert task_app.get_selected_index() == 1


def test_get_selected_index_without_selection(task_app):
    task_app.task_listbox.curselection.return_value = ()

    assert task_app.get_selected_index() is None
    to_do_list.messagebox.showinfo.assert_called_once()


def test_mark_only_selected_task_done(task_app):
    task_app.tasks = [
        {"task": "Первая задача", "Done": False},
        {"task": "Вторая задача", "Done": False},
    ]
    task_app.task_listbox.curselection.return_value = (1,)

    task_app.mark_done()

    assert task_app.tasks[0]["Done"] is False
    assert task_app.tasks[1]["Done"] is True
    to_do_list.save_tasks.assert_called_once_with(task_app.tasks)


def test_delete_selected_task(task_app):
    task_app.tasks = [
        {"task": "Оставить", "Done": False},
        {"task": "Удалить", "Done": False},
    ]
    task_app.task_listbox.curselection.return_value = (1,)

    task_app.delete_task()

    assert task_app.tasks == [{"task": "Оставить", "Done": False}]
    to_do_list.save_tasks.assert_called_once_with(task_app.tasks)


def test_delete_without_selection_keeps_task(task_app):
    task_app.tasks = [{"task": "Оставить", "Done": False}]
    task_app.task_listbox.curselection.return_value = ()

    task_app.delete_task()

    assert task_app.tasks == [{"task": "Оставить", "Done": False}]
    to_do_list.save_tasks.assert_not_called()


def test_clear_all_after_confirmation(task_app):
    task_app.tasks = [{"task": "Удалить", "Done": False}]
    to_do_list.messagebox.askyesno.return_value = True

    task_app.clear_all()

    assert task_app.tasks == []
    to_do_list.save_tasks.assert_called_once_with([])


def test_clear_all_cancel_keeps_tasks(task_app):
    task_app.tasks = [{"task": "Оставить", "Done": False}]
    to_do_list.messagebox.askyesno.return_value = False

    task_app.clear_all()

    assert task_app.tasks == [{"task": "Оставить", "Done": False}]
    to_do_list.save_tasks.assert_not_called()


def test_refresh_listbox_shows_number_status_and_deadline(task_app):
    task_app.tasks = [
        {"task": "Готово", "Done": True, "deadline": "18.12.2026"},
        {"task": "В работе", "Done": False},
    ]

    task_app.refresh_listbox()

    task_app.task_listbox.delete.assert_called_once_with(0, "end")
    first, second = task_app.task_listbox.insert.call_args_list
    assert first.args[1].startswith("1.")
    assert "Готово [✅] [до 18.12.2026]" in first.args[1]
    assert second.args[1].startswith("2.")
    assert "В работе [❌]" in second.args[1]
