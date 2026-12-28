import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function square should exist")
def test_function_exists():
    assert callable(run().get("square"))


@pytest.mark.it("square(6) should return 36")
def test_expected_output():
    assert run()["square"](6) == 36


@pytest.mark.it("square(47) should return 2209")
def test_expected_output_2():
    assert run()["square"](47) == 2209


@pytest.mark.it("square(-3) should return 9")
def test_expected_output_3():
    assert run()["square"](-3) == 9
