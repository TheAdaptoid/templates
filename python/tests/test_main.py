"""Test the starter greeting and command."""

import runpy
from inspect import getfile

import pytest

from python_template.main import main


def test_main_writes_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    """Check that the console entry point writes the greeting."""
    assert main() is None
    assert capsys.readouterr() == ("Hello, world!\n", "")


def test_running_as_script_writes_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    """Check that running the module directly writes the greeting."""
    runpy.run_path(getfile(main), run_name="__main__")

    assert capsys.readouterr() == ("Hello, world!\n", "")
