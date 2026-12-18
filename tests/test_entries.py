"""Тесты полей ввода названия задачи и дедлайна.

Проверяются ввод текста, цвет фона и ошибки при создании полей
с неверным цветом или в удалённом контейнере.
"""

import tkinter as tk

import pytest

from config import ENTRY_COLOR


def test_setup_text_entry_input(app):
    frame = tk.Frame(app.root)
    app.setup_text_entry(frame)
    app.text_entry.insert(0, 'Купить молоко')
    assert app.text_entry.get() == 'Купить молоко'


def test_setup_text_entry_background(app):
    frame = tk.Frame(app.root)
    app.setup_text_entry(frame)
    assert app.text_entry['bg'] == ENTRY_COLOR


def test_setup_text_entry_destroyed_frame(app):
    frame = tk.Frame(app.root)
    frame.destroy()
    with pytest.raises(tk.TclError):
        app.setup_text_entry(frame)


def test_setup_deadline_entry_input(app):
    app.setup_deadline_entry()
    app.deadline_entry.insert(0, '31.12.2026')
    assert app.deadline_entry.get() == '31.12.2026'


def test_setup_deadline_entry_background(app):
    app.setup_deadline_entry()
    assert app.deadline_entry['bg'] == ENTRY_COLOR


def test_setup_deadline_entry_invalid_color(app):
    app.ENTRY_COLOR = 'wrong_color'
    with pytest.raises(tk.TclError):
        app.setup_deadline_entry()
