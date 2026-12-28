import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


EXPECTED = [str(number) for number in range(1000, 3001) if set(str(number)) <= set("02468")]


@pytest.mark.it("The function all_digits_even should exist")
def test_function_exists():
    assert callable(run().get("all_digits_even"))


@pytest.mark.it("The function should return a string with the numbers separated by commas")
def test_returned_string():
    result = run()["all_digits_even"]()
    assert isinstance(result, str)
    assert result.replace(" ", "").split(",") == EXPECTED


@pytest.mark.it("Print the result on the console")
def test_output(capsys):
    run()
    assert ",".join(EXPECTED) in capsys.readouterr().out.replace(" ", "")
