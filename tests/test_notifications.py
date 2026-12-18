"""Тесты напоминаний о дедлайнах.

Проверяется, для каких задач появляются уведомления и когда назначается
следующая проверка. Отдельно проверяются повторный вызов в тот же день
и обработка некорректной даты.
"""

from datetime import datetime
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

import notifications


@pytest.fixture
def reminder_app(monkeypatch):
    clock = Mock(wraps=datetime)
    clock.now.return_value = datetime(2026, 12, 18)
    monkeypatch.setattr(notifications, "datetime", clock)
    warning = Mock()
    monkeypatch.setattr(notifications.messagebox, "showwarning", warning)
    app = SimpleNamespace(tasks=[], notified_deadlines=set(), root=Mock())
    return app, warning


@pytest.mark.parametrize(
    ("deadline", "message"),
    [
        ("17.12.2026", "Дедлайн просрочен"),
        ("18.12.2026", "Дедлайн сегодня"),
        ("19.12.2026", "Дедлайн завтра"),
    ],
)
def test_deadline_warning(reminder_app, deadline, message):
    app, warning = reminder_app
    app.tasks = [{"task": "Сдать проект", "Done": False, "deadline": deadline}]

    notifications.check_deadlines(app)

    warning.assert_called_once_with(
        "Дедлайны", f"{message}: Сдать проект", parent=app.root
    )
    app.root.after.assert_called_once_with(60000, notifications.check_deadlines, app)


def test_done_and_future_tasks_do_not_show_warning(reminder_app):
    app, warning = reminder_app
    app.tasks = [
        {"task": "Готово", "Done": True, "deadline": "18.12.2026"},
        {"task": "Через неделю", "Done": False, "deadline": "25.12.2026"},
        {"task": "Без срока", "Done": False},
    ]

    notifications.check_deadlines(app)

    warning.assert_not_called()


def test_warning_is_not_repeated_on_same_day(reminder_app):
    app, warning = reminder_app
    app.tasks = [
        {"task": "Сдать проект", "Done": False, "deadline": "18.12.2026"}
    ]

    notifications.check_deadlines(app)
    notifications.check_deadlines(app)

    assert warning.call_count == 1


def test_invalid_deadline_does_not_stop_reminders(reminder_app):
    app, warning = reminder_app
    app.tasks = [
        {"task": "Старая задача", "Done": False, "deadline": "не дата"},
        {"task": "Сдать проект", "Done": False, "deadline": "18.12.2026"},
    ]

    notifications.check_deadlines(app)

    warning.assert_called_once_with(
        "Дедлайны", "Дедлайн сегодня: Сдать проект", parent=app.root
    )
    app.root.after.assert_called_once()
