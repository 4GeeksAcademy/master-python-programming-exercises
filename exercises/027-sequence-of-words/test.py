import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function sequence_of_words should exist")
def test_function_exists():
    assert callable(run().get("sequence_of_words"))


@pytest.mark.it("sequence_of_words('without,hello,bag,world') should return 'bag,hello,without,world'")
def test_expected_output():
    assert run()["sequence_of_words"]("without,hello,bag,world").replace(", ", ",") == "bag,hello,without,world"


@pytest.mark.it("sequence_of_words('this,is,sorted') should return 'is,sorted,this'")
def test_expected_output_2():
    assert run()["sequence_of_words"]("this,is,sorted").replace(", ", ",") == "is,sorted,this"


@pytest.mark.it("sequence_of_words('No,pain,gain') should return 'No,gain,pain'")
def test_expected_output_3():
    assert run()["sequence_of_words"]("No,pain,gain").replace(", ", ",") == "No,gain,pain"
