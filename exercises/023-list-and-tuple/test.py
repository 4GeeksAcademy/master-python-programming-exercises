import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function list_and_tuple should exist")
def test_function_exists():
    assert callable(run().get("list_and_tuple"))


@pytest.mark.it("The function should return a list first and a tuple second")
def test_return_types():
    first, second = run()["list_and_tuple"](1, 2)
    assert isinstance(first, list)
    assert isinstance(second, tuple)


@pytest.mark.it("The list and the tuple should contain the numbers as strings")
def test_expected_values():
    first, second = run()["list_and_tuple"](34, 67, 55)
    assert first == ["34", "67", "55"]
    assert second == ("34", "67", "55")


@pytest.mark.it("The function should accept any number of arguments")
def test_any_number_of_arguments():
    first, second = run()["list_and_tuple"](7, 8, 9, 10, 11, 12)
    assert first == ["7", "8", "9", "10", "11", "12"]
    assert second == ("7", "8", "9", "10", "11", "12")
