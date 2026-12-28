import os
import re
import runpy

import mock
import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("Print the sum of the three numbers")
@pytest.mark.parametrize("numbers, total", [
    (["2", "3", "6"], "11"),
    (["0", "3", "7"], "10"),
    (["0", "0", "0"], "0"),
])
def test_sum(capsys, numbers, total):
    answers = iter(numbers)
    with mock.patch("builtins.input", lambda *args: next(answers)):
        run()
    assert re.search(rf"\b{total}\b", capsys.readouterr().out)
