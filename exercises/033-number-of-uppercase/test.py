import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function number_of_uppercase should exist")
def test_function_exists():
    assert callable(run().get("number_of_uppercase"))


@pytest.mark.it("The function should return a string with the number of uppercase and lowercase letters")
@pytest.mark.parametrize("text, expected", [
    ("Hello world!", "UPPERCASE 1 LOWERCASE 9"),
    ("LEARNING Python 3", "UPPERCASE 9 LOWERCASE 5"),
    ("123", "UPPERCASE 0 LOWERCASE 0"),
])
def test_expected_output(text, expected):
    # Spaces and line breaks are not compared
    assert run()["number_of_uppercase"](text).split() == expected.split()
