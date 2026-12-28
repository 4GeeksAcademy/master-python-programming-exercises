import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function total_cost should exist")
def test_function_exists():
    assert callable(run().get("total_cost"))


@pytest.mark.it("The function should return a tuple with two integers")
def test_return_type():
    result = run()["total_cost"](15, 22, 4)
    assert isinstance(result, tuple) and [type(value) for value in result] == [int, int]


@pytest.mark.it("total_cost(15, 22, 4) should return (60, 88)")
def test_expected_output():
    assert run()["total_cost"](15, 22, 4) == (60, 88)


@pytest.mark.it("total_cost(10, 15, 4) should return (40, 60)")
def test_expected_output_2():
    assert run()["total_cost"](10, 15, 4) == (40, 60)


@pytest.mark.it("total_cost(2, 50, 3) should return (7, 50)")
def test_expected_output_3():
    assert run()["total_cost"](2, 50, 3) == (7, 50)
