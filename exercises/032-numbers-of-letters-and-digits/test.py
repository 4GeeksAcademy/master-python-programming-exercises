import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function letters_and_digits should exist")
def test_function_exists():
    assert callable(run().get("letters_and_digits"))


@pytest.mark.it("The function should return a string with the number of letters and digits")
@pytest.mark.parametrize("text, expected", [
    ("hello world! 123", "LETTERS 10 DIGITS 3"),
    ("My name is C200 and i live in apartment 3H", "LETTERS 29 DIGITS 4"),
    ("2030", "LETTERS 0 DIGITS 4"),
])
def test_expected_output(text, expected):
    # Spaces and line breaks are not compared
    assert run()["letters_and_digits"](text).split() == expected.split()
