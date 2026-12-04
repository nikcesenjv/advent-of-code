import pytest

from lib import ports
from lib.errors import AocError
from lib.registry import CHOICES, PYTHON, get_language
from lib.scaffold import create_solution


def test_missing_ports_skips_python_and_existing_files(tmp_path):
    path, _ = create_solution(2024, 5, tmp_path, lang="go")
    path.write_text("package main")
    missing = ports.missing_ports(2024, 5, tmp_path)
    assert "go" not in missing and PYTHON not in missing
    assert len(missing) == len(CHOICES) - 2


def test_untouched_stubs_still_count_as_missing(tmp_path):
    before = ports.missing_ports(2024, 5, tmp_path)
    paths = ports.scaffold_ports(2024, 5, before, tmp_path)
    assert all(path.exists() for path in paths)
    assert ports.missing_ports(2024, 5, tmp_path) == before
    paths[0].write_text(paths[0].read_text() + "\n// an extra comment\n\n")
    assert ports.missing_ports(2024, 5, tmp_path) == before
    paths[0].write_text(paths[0].read_text() + "changed")
    assert ports.missing_ports(2024, 5, tmp_path) == before[1:]


def test_days_come_only_from_python_solutions():
    paths = ["solutions/2026/python/day03.py", "solutions/2019/python/day01.py",
             "solutions/2026/go/day05.go", "languages/python/utils.py", "README.md"]
    assert ports.days_in_paths(paths) == [(2019, 1), (2026, 3)]


def fake_answers(table):
    def answers(key, year, day, **_):
        if isinstance(table[key], Exception):
            raise table[key]

        return table[key]

    return answers


def test_verify_ports_reports_each_language(monkeypatch):
    monkeypatch.setattr(ports, "answers", fake_answers({
        PYTHON: {1: "10", 2: None},
        "go": {1: "10", 2: None},
        "rb": {1: "11", 2: None},
        "js": AocError("boom"),
    }))
    results = ports.verify_ports(2024, 25, ["go", "rb", "js"])
    assert results == {"go": None, "rb": "differs from Python in part 1", "js": "boom"}


def test_missing_part_is_a_difference():
    assert ports.compare({1: "1", 2: "2"}, {1: "1"}) == "differs from Python in part 2"


def test_verify_ports_needs_a_python_answer(monkeypatch):
    monkeypatch.setattr(ports, "answers", fake_answers({PYTHON: {1: None, 2: None}}))
    with pytest.raises(AocError):
        ports.verify_ports(2024, 5, ["go"])


@pytest.mark.parametrize("day, result, complete", [
    (5, {1: "1", 2: "2"}, True),
    (5, {1: "1", 2: None}, False),
    (25, {1: "1", 2: None}, True),
])
def test_only_complete_python_solutions_get_ported(monkeypatch, day, result, complete):
    monkeypatch.setattr(ports, "answers", fake_answers({PYTHON: result}))
    assert ports.is_complete(2024, day) is complete


@pytest.mark.parametrize("problem", [None, "differs"])
def test_collect_keeps_only_passing_ports(tmp_path, monkeypatch, problem):
    source, target = tmp_path / "source", tmp_path / "target"
    written, _ = create_solution(2024, 5, source, lang="go")
    written.write_text("package main")
    create_solution(2024, 5, source, lang="rb")
    monkeypatch.setattr(ports, "check_port", lambda *_: problem)

    results = ports.collect_ports(source, 2024, 5, ["go", "rb"], target)

    assert results == {"go": problem, "rb": "not written"}
    assert get_language("go").solution_path(2024, 5, target).exists() is (problem is None)
