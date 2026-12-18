"""Тесты сохранения и загрузки задач в формате JSON.

Проверяются создание и замена файла, чтение некорректного JSON,
сохранность прежних данных при ошибке записи и доступ к задачам
после смены рабочей папки.
"""

import json

import pytest

from storage import load_tasks, save_tasks


def test_save_and_load_tasks(tmp_path):
    path = tmp_path / "tasks.json"
    tasks = [{"task": "Сделать лабу", "Done": True, "deadline": "18.12.2026"}]

    save_tasks(tasks, path)

    assert load_tasks(path) == tasks


def test_save_empty_list_replaces_old_tasks(tmp_path):
    path = tmp_path / "tasks.json"
    save_tasks([{"task": "Старая задача", "Done": False}], path)

    save_tasks([], path)

    assert load_tasks(path) == []


def test_first_launch_creates_empty_list(tmp_path):
    path = tmp_path / "tasks.json"
    assert load_tasks(path) == []
    assert json.loads(path.read_text(encoding="utf-8")) == []


def test_load_invalid_json_raises_error(tmp_path):
    path = tmp_path / "tasks.json"
    path.write_text("{", encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        load_tasks(path)


def test_failed_save_keeps_previous_tasks(tmp_path):
    path = tmp_path / "tasks.json"
    tasks = [{"task": "Сделать лабу", "Done": False}]
    save_tasks(tasks, path)

    with pytest.raises(TypeError):
        save_tasks([object()], path)

    assert load_tasks(path) == tasks


def test_tasks_survive_change_of_folder(tmp_path, monkeypatch):
    monkeypatch.setattr("storage.TASKS_FILE", tmp_path / "tasks.json")
    other = tmp_path / "other"
    other.mkdir()
    monkeypatch.chdir(other)
    tasks = [{"task": "Доклад", "Done": True}]
    save_tasks(tasks)

    monkeypatch.chdir(tmp_path)
    assert load_tasks() == tasks
