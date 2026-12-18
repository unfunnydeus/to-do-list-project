"""Тесты графических кнопок приложения.

Проверяются цвет фона, ширина границы и обработка отсутствующих
изображений для каждой кнопки.
"""

import pytest

from config import BG_COLOR


def test_setup_add_button_background(app):
    assert app.setup_add_button(app.root)['bg'] == BG_COLOR


def test_setup_add_button_border(app):
    assert app.setup_add_button(app.root)['bd'] == 0


def test_setup_add_button_missing_image(app):
    app.paths[0] = 'assets/missing.png'
    with pytest.raises(FileNotFoundError):
        app.setup_add_button(app.root)


def test_setup_mark_done_button_background(app):
    assert app.setup_mark_done_button(app.root)['bg'] == BG_COLOR


def test_setup_mark_done_button_border(app):
    assert app.setup_mark_done_button(app.root)['bd'] == 0


def test_setup_mark_done_button_missing_image(app):
    app.paths[8] = 'assets/missing.png'
    with pytest.raises(FileNotFoundError):
        app.setup_mark_done_button(app.root)


def test_setup_delete_button_background(app):
    assert app.setup_delete_button(app.root)['bg'] == BG_COLOR


def test_setup_delete_button_border(app):
    assert app.setup_delete_button(app.root)['bd'] == 0


def test_setup_delete_button_missing_image(app):
    app.paths[4] = 'assets/missing.png'
    with pytest.raises(FileNotFoundError):
        app.setup_delete_button(app.root)


def test_setup_clear_button_background(app):
    assert app.setup_clear_button(app.root)['bg'] == BG_COLOR


def test_setup_clear_button_border(app):
    assert app.setup_clear_button(app.root)['bd'] == 0


def test_setup_clear_button_missing_image(app):
    app.paths[2] = 'assets/missing.png'
    with pytest.raises(FileNotFoundError):
        app.setup_clear_button(app.root)


def test_setup_exit_button_background(app):
    assert app.setup_exit_button()['bg'] == BG_COLOR


def test_setup_exit_button_border(app):
    assert app.setup_exit_button()['bd'] == 0


def test_setup_exit_button_missing_image(app):
    app.paths[6] = 'assets/missing.png'
    with pytest.raises(FileNotFoundError):
        app.setup_exit_button()
