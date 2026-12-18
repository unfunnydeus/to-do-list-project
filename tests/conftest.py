"""Общие фикстуры pytest для тестов интерфейса.

Фикстура application создаёт одно скрытое окно Tkinter на время сеанса.
После каждого теста, использующего фикстуру app, восстанавливаются пути
к изображениям и цвета текста, сообщений и полей ввода.
"""

import tkinter as tk

import pytest

from config import ENTRY_COLOR, INFO_LABEL_COLOR, MAIN_TEXT_COLOR
from to_do_list import ToDoList


@pytest.fixture(scope='session')
def application():
    window = tk.Tk()
    window.withdraw()
    yield ToDoList(window)
    window.destroy()


@pytest.fixture
def app(application):
    paths = application.paths.copy()
    yield application
    application.paths = paths
    application.MAIN_TEXT_COLOR = MAIN_TEXT_COLOR
    application.INFO_LABEL_COLOR = INFO_LABEL_COLOR
    application.ENTRY_COLOR = ENTRY_COLOR
