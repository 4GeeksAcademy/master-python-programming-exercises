import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function apple_sharing should exist")
def test_function_exists():
    assert callable(run().get("apple_sharing"))


@pytest.mark.it("The function should return a tuple with two integers")
def test_return_type():
    result = run()["apple_sharing"](6, 50)
    assert isinstance(result, tuple) and [type(value) for value in result] == [int, int]


@pytest.mark.it("apple_sharing(6, 50) should return (8, 2)")
def test_expected_output():
    assert run()["apple_sharing"](6, 50) == (8, 2)


@pytest.mark.it("apple_sharing(10, 54) should return (5, 4)")
def test_expected_output_2():
    assert run()["apple_sharing"](10, 54) == (5, 4)


@pytest.mark.it("apple_sharing(10, 58) should return (5, 8)")
def test_expected_output_3():
    assert run()["apple_sharing"](10, 58) == (5, 8)
