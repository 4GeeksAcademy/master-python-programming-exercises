import os
import runpy

import mock
import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


def run_with_input(text):
    """Execute app.py answering every input with the given text."""
    with mock.patch("builtins.input", lambda *args: text):
        return run()


@pytest.mark.it("The class InputOutString should exist")
def test_class_exists():
    assert isinstance(run_with_input("hello").get("InputOutString"), type)


@pytest.mark.it("The class should have the methods get_string and print_string")
def test_methods_exist():
    text_class = run_with_input("hello")["InputOutString"]
    assert callable(getattr(text_class, "get_string", None))
    assert callable(getattr(text_class, "print_string", None))


@pytest.mark.it("print_string should print in upper case the string obtained with get_string")
def test_methods_work_together(capsys):
    text = run_with_input("hello")["InputOutString"]()
    capsys.readouterr()
    with mock.patch("builtins.input", lambda *args: "Good morning"):
        text.get_string()
    text.print_string()
    assert "GOOD MORNING" in capsys.readouterr().out


@pytest.mark.it("Test the methods of your class")
def test_output(capsys):
    run_with_input("hello")
    assert "HELLO" in capsys.readouterr().out
