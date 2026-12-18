"""Сохранение и загрузка списка задач в формате JSON.

Если файла нет, при загрузке создаётся файл с пустым списком.
При сохранении новый список сначала записывается во временный файл,
который затем заменяет прежний файл задач.
"""

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from config import STORAGE_PATH


TASKS_FILE = Path(__file__).resolve().parent / STORAGE_PATH


def save_tasks(tasks, path=None):
    """Сохраняет список задач в JSON файл

    Записывает задачи, их статусы и дедлайны в файл.

    Args:
        tasks (list[dict]): Список задач для сохранения.
        path (str): Путь к файлу сохранения.

    Returns:
        None.

    Raises:
        OSError: Не удалось открыть или записать файл.
        TypeError: Данные невозможно преобразовать в JSON.
    """
    if path is None:
        path = TASKS_FILE
    path = Path(path)
    with TemporaryDirectory(dir=path.parent) as folder:
        temporary_file = Path(folder) / path.name
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, ensure_ascii=False, indent=4)
        temporary_file.replace(path)


def load_tasks(path=None):
    """Загружает список задач из JSON файл

    Считывает сохраненные задачи, их статусы и дедлайны.
    При первом запуске создаёт файл с пустым списком.

    Args:
        path (str): Путь к файлу сохранения.

    Returns:
        list[dict]: Список сохраненных задач или пустой
            список при отсутствии файла.

    Raises:
        json.JSONDecodeError: Некорректное содержимое JSON.
        OSError: Не удалось прочитать файл.
    """
    if path is None:
        path = TASKS_FILE
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        save_tasks([], path)
        return []
