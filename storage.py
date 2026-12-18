import json
from pathlib import Path
from tempfile import TemporaryDirectory


def save_tasks(tasks, path="tasks.json"):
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
    path = Path(path)
    with TemporaryDirectory(dir=path.parent) as folder:
        temporary_file = Path(folder) / path.name
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, ensure_ascii=False, indent=4)
        temporary_file.replace(path)


def load_tasks(path="tasks.json"):
    """Загружает список задач из JSON файл

    Считывает сохраненные задачи, их статусы и дедлайны.
    Если файл отсутствует, возвращает пустой список.

    Args:
        path (str): Путь к файлу сохранения.

    Returns:
        list[dict]: Список сохраненных задач или пустой
            список при отсутствии файла.

    Raises:
        json.JSONDecodeError: Некорректное содержимое JSON.
        OSError: Не удалось прочитать файл.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []