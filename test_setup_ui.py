import pytest
import tkinter as tk
from config import *

from to_do_list import *

window = tk.Tk()
app = ToDoList(window)

def test_setup_add_button1():
    assert app.setup_add_button(window)['bg'] == BG_COLOR

def test_setup_add_button2():
    assert app.setup_add_button(window)['bd'] == 0

def test_setup_add_button3():
    assert type(app.setup_add_button(window)['image']) != app.paths[0]


def test_setup_mark_done_button1():
    assert app.setup_mark_done_button(window)['bg'] == BG_COLOR

def test_setup_mark_done_button2():
    assert app.setup_mark_done_button(window)['bd'] == 0

def test_setup_mark_done_button3():
    assert type(app.setup_mark_done_button(window)['image']) != app.paths[8]


def test_setup_delete_button1():
    assert app.setup_delete_button(window)['bg'] == BG_COLOR

def test_setup_delete_button2():
    assert app.setup_delete_button(window)['bd'] == 0

def test_setup_delete_button3():
    assert type(app.setup_delete_button(window)['image']) != app.paths[4]


def test_setup_clear_button1():
    assert app.setup_clear_button(window)['bg'] == BG_COLOR

def test_setup_clear_button2():
    assert app.setup_clear_button(window)['bd'] == 0

def test_setup_clear_button3():
    assert type(app.setup_clear_button(window)['image']) != app.paths[2]


def test_setup_exit_button1():
    assert app.setup_exit_button()['bg'] == BG_COLOR

def test_setup_exit_button2():
    assert app.setup_exit_button()['bd'] == 0

def test_setup_exit_button3():
    assert type(app.setup_exit_button()['image']) != app.paths[6]
