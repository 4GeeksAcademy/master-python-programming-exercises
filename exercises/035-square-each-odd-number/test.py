import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function square_odd_numbers should exist")
def test_function_exists():
    assert callable(run().get("square_odd_numbers"))


@pytest.mark.it("square_odd_numbers('1,2,3,4,5,6,7,8,9') should return [1, 9, 25, 49, 81]")
def test_expected_output():
    assert run()["square_odd_numbers"]("1,2,3,4,5,6,7,8,9") == [1, 9, 25, 49, 81]


@pytest.mark.it("square_odd_numbers('10,11,13') should return [121, 169]")
def test_expected_output_2():
    assert run()["square_odd_numbers"]("10,11,13") == [121, 169]


@pytest.mark.it("square_odd_numbers('2,4,6') should return []")
def test_expected_output_3():
    assert run()["square_odd_numbers"]("2,4,6") == []
