import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function car_route should exist")
def test_function_exists():
    assert callable(run().get("car_route"))


@pytest.mark.it("car_route(20, 40) should return 2")
def test_expected_output():
    assert run()["car_route"](20, 40) == 2


@pytest.mark.it("car_route(20, 900) should return 45")
def test_expected_output_2():
    assert run()["car_route"](20, 900) == 45


@pytest.mark.it("car_route(35, 50) should return 2")
def test_expected_output_3():
    assert run()["car_route"](35, 50) == 2


@pytest.mark.it("car_route(659, 1857) should return 3")
def test_expected_output_4():
    assert run()["car_route"](659, 1857) == 3
