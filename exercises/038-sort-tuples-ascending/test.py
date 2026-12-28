import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function sort_tuples_ascending should exist")
def test_function_exists():
    assert callable(run().get("sort_tuples_ascending"))


@pytest.mark.it("The function should return the expected output")
def test_expected_output():
    assert run()["sort_tuples_ascending"](["Tom,19,80", "John,20,90", "Jony,17,91", "Jony,17,93", "Jason,21,85"]) == [
        ("Jason", "21", "85"),
        ("John", "20", "90"),
        ("Jony", "17", "91"),
        ("Jony", "17", "93"),
        ("Tom", "19", "80"),
    ]


@pytest.mark.it("The function should return the expected output (case 2)")
def test_expected_output_2():
    assert run()["sort_tuples_ascending"](["Tomas,25,27", "Martin,23,30"]) == [("Martin", "23", "30"), ("Tomas", "25", "27")]


@pytest.mark.it("With the same name, the function should sort by age and then by score")
def test_same_name():
    data = ["Ana,30,10", "Ana,25,90", "Ana,25,40"]
    assert run()["sort_tuples_ascending"](data) == [("Ana", "25", "40"), ("Ana", "25", "90"), ("Ana", "30", "10")]
