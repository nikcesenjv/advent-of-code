"""Command-line defaults; no network or Docker."""

import pytest

import aoc
from lib.registry import PYTHON


@pytest.mark.parametrize("argv, expected", [
    ([], [PYTHON]),
    (["--lang", "go"], ["go"]),
    (["--lang", "go", "py", "go"], ["go", "py"]),
])
def test_new_creates_python_unless_languages_are_chosen(monkeypatch, tmp_path, argv, expected):
    created = []

    def fake_create(year, day, lang):
        created.append(lang)
        return tmp_path / lang, True

    monkeypatch.setattr(aoc, "create_solution", fake_create)
    monkeypatch.setattr(aoc, "ensure_input", lambda *a: (tmp_path / "in", False))
    monkeypatch.setattr(aoc, "ensure_example", lambda *a: (tmp_path / "ex", "cached"))

    assert aoc.main(["--new", "1", "2019", *argv]) == 0
    assert created == expected


def test_run_takes_only_one_language():
    with pytest.raises(SystemExit):
        aoc.main(["--run", "1", "2019", "--lang", "go", "java"])
