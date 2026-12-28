import os
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("The function valid_password should exist")
def test_function_exists():
    assert callable(run().get("valid_password"))


@pytest.mark.it("The function should accept the passwords that meet all the criteria")
@pytest.mark.parametrize("password", ["ABd1234@1", "Lmd4567@2", "aB3$ef", "aB3#efghijkl"])
def test_valid_passwords(password):
    assert run()["valid_password"](password) == "Valid password"


@pytest.mark.it("The function should reject the passwords that do not meet one of the criteria")
@pytest.mark.parametrize("password, reason", [
    ("ABD1234@1", "it has no lowercase letters"),
    ("ABdefgh@i", "it has no numbers"),
    ("abd1234@1", "it has no uppercase letters"),
    ("ABd123451", "it has none of the characters $#@"),
    ("aB3$e", "it has less than 6 characters"),
    ("aB3$efghijklm", "it has more than 12 characters"),
])
def test_invalid_passwords(password, reason):
    assert run()["valid_password"](password) == "Invalid password. Please try again", reason
