import os
import re
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def source():
    """Return the code of app.py without comments."""
    with open(APP, encoding="utf-8") as file:
        return re.sub(r"#.*", "", file.read())


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The class DivisibleBySevenIterator should exist")
def test_class_exists():
    assert isinstance(run().get("DivisibleBySevenIterator"), type)


@pytest.mark.it("The method generate_divisible_by_seven should use yield")
def test_is_generator():
    numbers = run()["DivisibleBySevenIterator"](21).generate_divisible_by_seven()
    assert iter(numbers) is numbers and not isinstance(numbers, (list, tuple))
    assert re.search(r"\byield\b", source())


@pytest.mark.it("The method should generate the numbers divisible by 7 between 0 and n, both included")
@pytest.mark.parametrize("n, expected", [(21, [0, 7, 14, 21]), (30, [0, 7, 14, 21, 28]), (5, [0])])
def test_generated_numbers(n, expected):
    assert list(run()["DivisibleBySevenIterator"](n).generate_divisible_by_seven()) == expected
