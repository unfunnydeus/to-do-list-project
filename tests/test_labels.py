"""Тесты заголовка приложения, подписей к полям ввода и строки сообщений.

Проверяются размеры изображения, текст и цвета надписей, а также ошибки
при отсутствии изображения или неверном названии цвета.
"""

import tkinter as tk

import pytest

from config import BG_COLOR, INFO_LABEL_COLOR, MAIN_TEXT_COLOR


def test_setup_title_label_image_size(app):
    app.setup_title_label()
    label = app.root.winfo_children()[-1]
    assert label.image.width() == 404
    assert label.image.height() == 101


def test_setup_title_label_background(app):
    app.setup_title_label()
    label = app.root.winfo_children()[-1]
    assert label['bg'] == BG_COLOR


def test_setup_title_label_missing_image(app):
    app.paths[10] = 'assets/missing.png'
    with pytest.raises(FileNotFoundError):
        app.setup_title_label()


def test_setup_entry_text_label_text(app):
    app.setup_entry_text_label()
    label = app.root.winfo_children()[-1]
    assert label['text'] == 'Введите название задачи:'


def test_setup_entry_text_label_color(app):
    app.setup_entry_text_label()
    label = app.root.winfo_children()[-1]
    assert label['fg'] == MAIN_TEXT_COLOR


def test_setup_entry_text_label_invalid_color(app):
    app.MAIN_TEXT_COLOR = 'wrong_color'
    with pytest.raises(tk.TclError):
        app.setup_entry_text_label()


def test_setup_deadline_text_label_text(app):
    app.setup_deadline_text_label()
    label = app.root.winfo_children()[-1]
    assert label['text'] == 'Введите дедлайн задачи (формат: dd.mm.yyyy):'


def test_setup_deadline_text_label_color(app):
    app.setup_deadline_text_label()
    label = app.root.winfo_children()[-1]
    assert label['fg'] == MAIN_TEXT_COLOR


def test_setup_deadline_text_label_invalid_color(app):
    app.MAIN_TEXT_COLOR = 'wrong_color'
    with pytest.raises(tk.TclError):
        app.setup_deadline_text_label()


def test_setup_info_label_empty(app):
    app.setup_info_label()
    assert app.info_label['text'] == ''


def test_setup_info_label_color(app):
    app.setup_info_label()
    assert app.info_label['fg'] == INFO_LABEL_COLOR


def test_setup_info_label_invalid_color(app):
    app.INFO_LABEL_COLOR = 'wrong_color'
    with pytest.raises(tk.TclError):
        app.setup_info_label()
