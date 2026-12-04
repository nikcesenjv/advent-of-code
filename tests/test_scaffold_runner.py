import io
from types import SimpleNamespace

import pytest

from lib.errors import AocError
from languages.python.runner import run_file, serve, solve
from lib.paths import input_path
from lib.registry import get_language
from lib.runner import read_input
from lib.scaffold import create_solution, ensure_example, ensure_input, extract_example
from lib.state import SubmissionLog


class FakeClient:
    def __init__(self, input_text="1\n2\n", page="<pre><code>a\nb &lt;c&gt;\n</code></pre>"):
        self.input_text, self.page = input_text, page
        self.input_calls = 0

    def fetch_input(self, year, day):
        self.input_calls += 1

        return self.input_text

    def fetch_description(self, year, day):
        return self.page


def test_create_solution_never_overwrites(tmp_path):
    path, created = create_solution(2024, 5, tmp_path)
    assert created and path == get_language("py").solution_path(2024, 5, tmp_path)
    path.write_text("# my work")
    _, created = create_solution(2024, 5, tmp_path)
    assert not created and path.read_text() == "# my work"


def test_generated_template_is_valid_python(tmp_path):
    path, _ = create_solution(2024, 5, tmp_path)
    compile(path.read_text(), str(path), "exec")
    assert "day05.py" in path.read_text()


def test_input_is_cached(tmp_path):
    client = FakeClient()
    _, downloaded = ensure_input(lambda: client, 2024, 5, root=tmp_path)
    _, again = ensure_input(lambda: client, 2024, 5, root=tmp_path)
    assert (downloaded, again, client.input_calls) == (True, False, 1)
    ensure_input(lambda: client, 2024, 5, force=True, root=tmp_path)
    assert client.input_calls == 2


def test_cached_input_does_not_even_create_a_client(tmp_path):
    ensure_input(lambda: FakeClient(), 2024, 5, root=tmp_path)

    def boom():
        raise AssertionError("client must not be created")

    ensure_input(boom, 2024, 5, root=tmp_path)


def test_extract_example_unescapes_first_block():
    assert extract_example("<pre><code>x &amp; y\n</code></pre><pre><code>2</code></pre>") == "x & y\n"
    assert extract_example("<p>nothing</p>") is None


def test_example_extracted_or_empty_fallback(tmp_path):
    path, status = ensure_example(lambda: FakeClient(), 2024, 5, tmp_path)
    assert status == "extracted" and path.read_text() == "a\nb <c>\n"
    path2, status2 = ensure_example(lambda: FakeClient(page="<p>none</p>"), 2024, 6, tmp_path)
    assert status2 == "empty" and path2.read_text() == ""


def test_solve_parse_is_optional_and_missing_part_is_reported():
    mod = SimpleNamespace(part1=lambda d: len(d))
    assert solve(mod, "abc", 1)[0] == 3
    mod = SimpleNamespace(parse=lambda s: s.split(), part2=lambda d: d)
    assert solve(mod, "a b", 2)[0] == ["a", "b"]
    with pytest.raises(SystemExit, match="part1"):
        solve(mod, "x", 1)


def test_container_mode_keeps_stdout_for_the_answer(tmp_path, monkeypatch, capsys):
    path = tmp_path / "day05.py"
    path.write_text("def part1(d):\n    print('debug')\n    return int(d)\n\ndef part2(d):\n    pass\n")
    for part, expected in ((1, "41\n"), (2, "")):
        monkeypatch.setattr("sys.stdin", io.StringIO("41\n"))
        serve(path, part)
        assert capsys.readouterr().out == expected


def test_solution_file_runs_directly(tmp_path, capsys):
    path, _ = create_solution(2024, 5, tmp_path)
    with pytest.raises(SystemExit, match="missing or empty"):
        run_file(str(path), [])

    input_path(2024, 5, root=tmp_path).parent.mkdir(parents=True)
    input_path(2024, 5, root=tmp_path).write_text("41\n")
    run_file(str(path), [], module=SimpleNamespace(part1=lambda d: int(d), part2=lambda d: None))
    out = capsys.readouterr().out
    assert "Part 1: 41" in out and "not implemented" in out

    with pytest.raises(SystemExit, match="cannot infer"):
        run_file("solutions/foo/bar.py", [])


def test_missing_or_empty_input(tmp_path):
    with pytest.raises(AocError, match="not found"):
        read_input(2024, 5, root=tmp_path)

    ex = input_path(2024, 5, example=True, root=tmp_path)
    ex.parent.mkdir(parents=True)
    ex.write_text("")
    with pytest.raises(AocError, match="empty"):
        read_input(2024, 5, example=True, root=tmp_path)


def test_submission_log_remembers_wrong_answers(tmp_path):
    log = SubmissionLog(tmp_path / "s.json")
    assert log.wrong_hint(2024, 5, 1, "7") is None
    log.record_wrong(2024, 5, 1, "7", "too low")
    log.record_wrong(2024, 5, 1, "8")
    log2 = SubmissionLog(tmp_path / "s.json")  # persisted
    assert log2.wrong_hint(2024, 5, 1, "7") == "too low"
    assert log2.wrong_hint(2024, 5, 1, "8") == ""
    assert log2.wrong_hint(2024, 5, 2, "7") is None  # other part unaffected
    log2.record_correct(2024, 5, 1, "9")
    assert log2.correct_answer(2024, 5, 1) == "9"
