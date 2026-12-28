import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function digital_clock should exist")
def test_function_exists():
    assert callable(run().get("digital_clock"))


@pytest.mark.it("The function should return a tuple with two integers")
def test_return_type():
    result = run()["digital_clock"](150)
    assert isinstance(result, tuple) and [type(value) for value in result] == [int, int]


@pytest.mark.it("digital_clock(150) should return (2, 30)")
def test_expected_output():
    assert run()["digital_clock"](150) == (2, 30)


@pytest.mark.it("digital_clock(194) should return (3, 14)")
def test_expected_output_2():
    assert run()["digital_clock"](194) == (3, 14)


@pytest.mark.it("digital_clock(0) should return (0, 0)")
def test_expected_output_3():
    assert run()["digital_clock"](0) == (0, 0)


@pytest.mark.it("digital_clock(1439) should return (23, 59)")
def test_expected_output_4():
    assert run()["digital_clock"](1439) == (23, 59)
