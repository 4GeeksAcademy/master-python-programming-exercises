import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


def printed_lines(capsys, text):
    """Call the function and return the lines that it prints, without spaces."""
    function = run()["compute_word_frequency"]
    capsys.readouterr()
    function(text)
    return capsys.readouterr().out.replace(" ", "").splitlines()


@pytest.mark.it("The function compute_word_frequency should exist")
def test_function_exists():
    assert callable(run().get("compute_word_frequency"))


@pytest.mark.it("Print each word with its frequency on a new line, sorted alphanumerically")
def test_output(capsys):
    text = "New to Python or choosing between Python 2 and Python 3? Read Python 2 or Python 3."
    assert printed_lines(capsys, text) == [
        "2:2", "3.:1", "3?:1", "New:1", "Python:5", "Read:1", "and:1", "between:1", "choosing:1", "or:2", "to:1",
    ]


@pytest.mark.it("The function should work with a different text")
def test_other_text(capsys):
    assert printed_lines(capsys, "one two one") == ["one:2", "two:1"]
