import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("Print 'Hello World' on the console")
def test_output(capsys):
    run()
    assert "Hello World" in capsys.readouterr().out.splitlines()
