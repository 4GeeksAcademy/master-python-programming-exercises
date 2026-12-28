import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function two_dimensional_list should exist")
def test_function_exists():
    assert callable(run().get("two_dimensional_list"))


@pytest.mark.it("two_dimensional_list(3, 5) should return [[0, 0, 0, 0, 0], [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]]")
def test_expected_output():
    assert run()["two_dimensional_list"](3, 5) == [[0, 0, 0, 0, 0], [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]]


@pytest.mark.it("two_dimensional_list(2, 7) should return [[0, 0, 0, 0, 0, 0, 0], [0, 1, 2, 3, 4, 5, 6]]")
def test_expected_output_2():
    assert run()["two_dimensional_list"](2, 7) == [[0, 0, 0, 0, 0, 0, 0], [0, 1, 2, 3, 4, 5, 6]]


@pytest.mark.it("two_dimensional_list(1, 10) should return [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]")
def test_expected_output_3():
    assert run()["two_dimensional_list"](1, 10) == [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
