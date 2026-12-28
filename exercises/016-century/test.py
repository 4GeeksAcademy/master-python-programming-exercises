import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function century should exist")
def test_function_exists():
    assert callable(run().get("century"))


@pytest.mark.it("century(2001) should return 21")
def test_expected_output():
    assert run()["century"](2001) == 21


@pytest.mark.it("century(2000) should return 20")
def test_expected_output_2():
    assert run()["century"](2000) == 20


@pytest.mark.it("century(1900) should return 19")
def test_expected_output_3():
    assert run()["century"](1900) == 19


@pytest.mark.it("century(1901) should return 20")
def test_expected_output_4():
    assert run()["century"](1901) == 20


@pytest.mark.it("century(2101) should return 22")
def test_expected_output_5():
    assert run()["century"](2101) == 22
