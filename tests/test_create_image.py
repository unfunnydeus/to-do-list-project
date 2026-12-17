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
