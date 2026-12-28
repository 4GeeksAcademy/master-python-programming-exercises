import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function two_digits should exist")
def test_function_exists():
    assert callable(run().get("two_digits"))


@pytest.mark.it("The function should return a tuple with two integers")
def test_return_type():
    result = run()["two_digits"](30)
    assert isinstance(result, tuple) and [type(value) for value in result] == [int, int]


@pytest.mark.it("two_digits(30) should return (3, 0)")
def test_expected_output():
    assert run()["two_digits"](30) == (3, 0)


@pytest.mark.it("two_digits(45) should return (4, 5)")
def test_expected_output_2():
    assert run()["two_digits"](45) == (4, 5)


@pytest.mark.it("two_digits(79) should return (7, 9)")
def test_expected_output_3():
    assert run()["two_digits"](79) == (7, 9)
