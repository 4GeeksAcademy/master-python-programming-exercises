import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function last_two_digits should exist")
def test_function_exists():
    assert callable(run().get("last_two_digits"))


@pytest.mark.it("The function should return an integer")
def test_return_type():
    result = run()["last_two_digits"](1234)
    assert type(result) is int


@pytest.mark.it("last_two_digits(1234) should return 34")
def test_expected_output():
    assert run()["last_two_digits"](1234) == 34


@pytest.mark.it("last_two_digits(30) should return 30")
def test_expected_output_2():
    assert run()["last_two_digits"](30) == 30


@pytest.mark.it("last_two_digits(212) should return 12")
def test_expected_output_3():
    assert run()["last_two_digits"](212) == 12


@pytest.mark.it("last_two_digits(10) should return 10")
def test_expected_output_4():
    assert run()["last_two_digits"](10) == 10
