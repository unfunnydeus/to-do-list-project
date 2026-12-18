
import pytest
from unittest.mock import Mock, patch

from to_do_list import ToDoList


@pytest.fixture
def app():
    """Создаёт объект приложения без запуска Tkinter."""
    app = ToDoList.__new__(ToDoList)

    app.tasks = [
        {"task": "Первая задача", "Done": False, "deadline": None},
        {"task": "Вторая задача", "Done": False, "deadline": "20.12.2026"},
        {"task": "Третья задача", "Done": True, "deadline": None}
    ]

    app.task_listbox = Mock()
    app.task_listbox.curselection.return_value = (0,)

    app.info_label = Mock()

    return app


# =========================
# ТЕСТЫ parse_deadline()
# =========================

@pytest.mark.parametrize(
    "raw_date, expected",
    [
        ("09.02.2026", "09.02.2026"),
        ("9.2.26", "09.02.2026"),
        ("09/02/2026", "09.02.2026"),
        ("9/2/26", "09.02.2026"),
        ("2026-02-09", "09.02.2026"),
        ("  9.2.26  ", "09.02.2026"),
        ("29.02.2024", "29.02.2024"),
    ]
)
def test_parse_deadline_valid(app, raw_date, expected):
    """Проверяет корректные варианты ввода даты."""
    assert app.parse_deadline(raw_date) == expected


def test_parse_deadline_empty(app):
    """Пустая строка должна возвращать None."""
    assert app.parse_deadline("") is None


@pytest.mark.parametrize(
    "raw_date",
    [
        "abc",
        "12.05",
        "12.05.2026.10",
        "aa.bb.cccc",
        "12.05.2",
        "31.02.2026",
        "29.02.2025",
        "32.01.2026",
        "15.13.2026",
    ]
)
def test_parse_deadline_invalid(app, raw_date):
    """Неправильная дата должна возвращать False."""
    with patch("to_do_list.messagebox.showerror") as error_mock:
        assert app.parse_deadline(raw_date) is False
        error_mock.assert_called_once()


# =========================
# ТЕСТЫ get_selected_index()
# =========================

def test_get_selected_index(app):
    """Возвращает индекс выбранной задачи."""
    app.task_listbox.curselection.return_value = (1,)

    assert app.get_selected_index() == 1


def test_get_selected_index_no_selection(app):
    """При отсутствии выбора возвращает None."""
    app.task_listbox.curselection.return_value = ()

    with patch("to_do_list.messagebox.showinfo") as info_mock:
        assert app.get_selected_index() is None
        info_mock.assert_called_once()


# =========================
# ТЕСТЫ mark_done()
# =========================

def test_mark_done(app):
    """Отмечает выбранную задачу выполненной."""
    app.task_listbox.curselection.return_value = (0,)

    with patch("to_do_list.save_tasks") as save_mock:
        app.mark_done()

    assert app.tasks[0]["Done"] is True
    save_mock.assert_called_once_with(app.tasks)
    app.info_label.config.assert_called_once_with(
        text="Task marked as done!"
    )
    app.task_listbox.delete.assert_called_once()


def test_mark_done_no_selection(app):
    """Не изменяет задачи, если ничего не выбрано."""
    app.task_listbox.curselection.return_value = ()

    with patch("to_do_list.save_tasks") as save_mock:
        app.mark_done()

    assert app.tasks[0]["Done"] is False
    save_mock.assert_not_called()


# =========================
# ТЕСТЫ delete_task()
# =========================

def test_delete_task(app):
    """Удаляет выбранную задачу."""
    app.task_listbox.curselection.return_value = (1,)

    with patch("to_do_list.save_tasks") as save_mock:
        app.delete_task()

    assert len(app.tasks) == 2
    assert app.tasks[0]["task"] == "Первая задача"
    assert app.tasks[1]["task"] == "Третья задача"

    save_mock.assert_called_once_with(app.tasks)
    app.info_label.config.assert_called_once_with(
        text="Deleted task: Вторая задача"
    )
    app.task_listbox.delete.assert_called_once()


def test_delete_task_no_selection(app):
    """Не удаляет задачи, если ничего не выбрано."""
    app.task_listbox.curselection.return_value = ()

    original_tasks = app.tasks.copy()

    with patch("to_do_list.save_tasks") as save_mock:
        app.delete_task()

    assert app.tasks == original_tasks
    save_mock.assert_not_called()


# =========================
# ТЕСТЫ clear_all()
# =========================

def test_clear_all_confirmed(app):
    """Очищает список после подтверждения."""
    with patch("to_do_list.messagebox.askyesno", return_value=True), \
         patch("to_do_list.save_tasks") as save_mock:

        app.clear_all()

    assert app.tasks == []
    save_mock.assert_called_once_with(app.tasks)
    app.task_listbox.delete.assert_called_once()
    app.info_label.config.assert_called_once_with(
        text="All tasks cleared!"
    )


def test_clear_all_cancelled(app):
    """Не очищает список, если пользователь отказался."""
    original_tasks = app.tasks.copy()

    with patch("to_do_list.messagebox.askyesno", return_value=False), \
         patch("to_do_list.save_tasks") as save_mock:

        app.clear_all()

    assert app.tasks == original_tasks
    save_mock.assert_not_called()


def test_clear_all_empty(app):
    """Обрабатывает попытку очистить пустой список."""
    app.tasks = []

    with patch("to_do_list.messagebox.askyesno") as confirm_mock, \
         patch("to_do_list.save_tasks") as save_mock:

        app.clear_all()

    assert app.tasks == []
    confirm_mock.assert_not_called()
    save_mock.assert_not_called()

    app.info_label.config.assert_called_once_with(
        text="No tasks to clear."
    )
