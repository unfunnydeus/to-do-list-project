"""Тесты проверки папки assets и путей к изображениям."""

from pathlib import Path

import pytest

from to_do_list import ToDoList


@pytest.fixture
def app():
    """Создать объект ToDoList без запуска графического интерфейса."""
    return ToDoList.__new__(ToDoList)


def set_project_file(monkeypatch, project_dir):
    """Указать временный каталог как каталог проекта."""
    monkeypatch.setattr("to_do_list.__file__", str(project_dir / "to_do_list.py"))


def create_assets(directory, filenames):
    """Создать каталог и указанные в тесте файлы изображений."""
    directory.mkdir(parents=True, exist_ok=True)
    for filename in filenames:
        (directory / filename).write_bytes(b"image")


def test_check_assets_when_directory_and_files_exist(tmp_path, monkeypatch, app):
    assets_dir = tmp_path / "assets"
    filenames = ["first.png", "second.png"]
    create_assets(assets_dir, filenames)
    set_project_file(monkeypatch, tmp_path)

    app.paths = [f"./assets/{name}" for name in filenames]
    monkeypatch.setattr("builtins.input", lambda _: pytest.fail("Ввод не должен запрашиваться"))

    app.check_assets()

    assert app.paths == [str((assets_dir / name).resolve()) for name in filenames]


def test_check_assets_when_assets_directory_is_missing(tmp_path, monkeypatch, app):
    project_dir = tmp_path / "project"
    project_dir.mkdir()
    external_assets = tmp_path / "external_assets"
    filenames = ["first.png", "second.png"]
    create_assets(external_assets, filenames)
    set_project_file(monkeypatch, project_dir)

    app.paths = [f"./assets/{name}" for name in filenames]
    monkeypatch.setattr("builtins.input", lambda _: str(external_assets))

    app.check_assets()

    assert app.paths == [str((external_assets / name).resolve()) for name in filenames]


def test_check_assets_retries_invalid_assets_directory(tmp_path, monkeypatch, app):
    project_dir = tmp_path / "project"
    project_dir.mkdir()
    external_assets = tmp_path / "external_assets"
    create_assets(external_assets, ["first.png"])
    set_project_file(monkeypatch, project_dir)

    answers = iter([str(tmp_path / "missing_directory"), str(external_assets)])
    app.paths = ["./assets/first.png"]
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    app.check_assets()

    assert app.paths == [str((external_assets / "first.png").resolve())]


def test_check_assets_when_one_image_is_missing(tmp_path, monkeypatch, app):
    assets_dir = tmp_path / "assets"
    assets_dir.mkdir()
    replacement = tmp_path / "replacement.png"
    replacement.write_bytes(b"image")
    (assets_dir / "first.png").write_bytes(b"image")
    set_project_file(monkeypatch, tmp_path)

    app.paths = ["./assets/first.png", "./assets/second.png"]
    monkeypatch.setattr("builtins.input", lambda _: str(replacement))

    app.check_assets()

    assert app.paths == [
        str((assets_dir / "first.png").resolve()),
        str(replacement.resolve()),
    ]


def test_check_assets_retries_invalid_image_path(tmp_path, monkeypatch, app):
    assets_dir = tmp_path / "assets"
    assets_dir.mkdir()
    replacement = tmp_path / "replacement.png"
    replacement.write_bytes(b"image")
    set_project_file(monkeypatch, tmp_path)

    answers = iter([str(tmp_path / "missing.png"), str(replacement)])
    app.paths = ["./assets/missing.png"]
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    app.check_assets()

    assert app.paths == [str(replacement.resolve())]


def test_check_assets_stops_when_console_input_is_unavailable(
    tmp_path, monkeypatch, app
):
    project_dir = tmp_path / "project"
    project_dir.mkdir()
    set_project_file(monkeypatch, project_dir)
    app.paths = ["./assets/first.png"]

    def unavailable_input(_):
        raise OSError("stdin is unavailable")

    monkeypatch.setattr("builtins.input", unavailable_input)

    # Функция должна завершиться без необработанной ошибки.
    app.check_assets()

    assert app.paths == ["./assets/first.png"]
