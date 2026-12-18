"""Настройки окна, оформления, хранения задач и горячих клавиш.

Attributes:
    WINDOW_TITLE (str): Заголовок главного окна.
    WINDOW_WIDTH (int): Ширина окна в пикселях.
    WINDOW_HEIGHT (int): Высота окна в пикселях.
    WINDOW_RESIZABLE (bool): Разрешено ли изменять размер окна.
    BG_COLOR (str): Цвет фона приложения.
    MAIN_TEXT_COLOR (str): Основной цвет текста.
    BORDER_COLOR (str): Цвет границ элементов интерфейса.
    ENTRY_COLOR (str): Цвет фона полей ввода и списка задач.
    INFO_LABEL_COLOR (str): Цвет сообщения о последнем действии.
    FONT_FAMILY (str): Название шрифта.
    FONT_SIZE (int): Размер основного шрифта.
    INFO_FONT_SIZE (int): Размер шрифта информационных сообщений.
    STORAGE_PATH (str): Путь к файлу задач относительно папки модуля storage.
    AUTOSAVE (bool): Флаг автоматического сохранения задач.
    HOTKEYS (dict[str, str]): Соответствие действий сочетаниям клавиш Tkinter.
"""

# Window
WINDOW_TITLE = "To-Do List"
WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
WINDOW_RESIZABLE = True

# Colors
BG_COLOR = "#02123C"
MAIN_TEXT_COLOR = "#F3F5FF"
BORDER_COLOR = "#888888"
ENTRY_COLOR = "#192439"
INFO_LABEL_COLOR = "#888888"

# Fonts
FONT_FAMILY = "Helvetica"
FONT_SIZE = 14
INFO_FONT_SIZE = 11

# Storage
STORAGE_PATH = "tasks.json"
AUTOSAVE = True

# Hotkeys
HOTKEYS = {
    "add_task": "<Return>",
    "delete_task": "<Delete>",
    "mark_done": "<Control-d>",
    "clear_all": "<Control-Shift-D>",
    "focus_entry": "<Control-n>"
}