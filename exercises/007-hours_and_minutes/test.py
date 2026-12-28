import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function hours_minutes should exist")
def test_function_exists():
    assert callable(run().get("hours_minutes"))


@pytest.mark.it("The function should return a tuple with two integers")
def test_return_type():
    result = run()["hours_minutes"](60)
    assert isinstance(result, tuple) and [type(value) for value in result] == [int, int]


@pytest.mark.it("hours_minutes(60) should return (0, 1)")
def test_expected_output():
    assert run()["hours_minutes"](60) == (0, 1)


@pytest.mark.it("hours_minutes(3900) should return (1, 5)")
def test_expected_output_2():
    assert run()["hours_minutes"](3900) == (1, 5)


@pytest.mark.it("hours_minutes(4500) should return (1, 15)")
def test_expected_output_3():
    assert run()["hours_minutes"](4500) == (1, 15)


@pytest.mark.it("hours_minutes(7320) should return (2, 2)")
def test_expected_output_4():
    assert run()["hours_minutes"](7320) == (2, 2)
