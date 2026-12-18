"""Тесты загрузки и изменения размера изображений.

Проверяются размеры изображения до и после масштабирования, ошибки
при отсутствии файла и отрицательной ширине, а также запуск приложения
без изображений.
"""

import pytest


def test_create_image_original_size(app):
    image = app.create_image('assets/add_button.png')
    assert image.width() == 2172
    assert image.height() == 724


def test_create_image_resize(app):
    image = app.create_image('assets/add_button.png', 180, 60)
    assert image.width() == 180
    assert image.height() == 60


def test_create_image_missing_file(app):
    with pytest.raises(FileNotFoundError):
        app.create_image('assets/missing.png')


def test_create_image_negative_width(app):
    with pytest.raises(ValueError):
        app.create_image('assets/add_button.png', -10, 60)


def test_start_without_assets(application, tmp_path, monkeypatch):
    import tkinter as tk
    from to_do_list import ToDoList

    monkeypatch.setattr("to_do_list.__file__", str(tmp_path / "to_do_list.py"))
    monkeypatch.setattr("to_do_list.load_tasks", lambda: [])
    window = tk.Toplevel(application.root)
    try:
        app = ToDoList(window)
        assert app.task_listbox.size() == 0
    finally:
        window.destroy()
