from types import SimpleNamespace

import pytest

from lib.errors import AocError
from lib.paths import input_path, solution_path
from lib.runner import parse_solution_path, run_day, run_part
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
    assert created and path == solution_path(2024, 5, tmp_path)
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


def test_parse_solution_path():
    assert parse_solution_path("solutions/2024/day05.py") == (2024, 5)
    with pytest.raises(AocError):
        parse_solution_path("solutions/foo/bar.py")


def test_run_part_parse_optional_and_timed():
    mod = SimpleNamespace(part1=lambda d: len(d))
    answer, _, _ = run_part(mod, "abc", 1)
    assert answer == 3
    mod = SimpleNamespace(parse=lambda s: s.split(), part2=lambda d: d)
    assert run_part(mod, "a b", 2)[0] == ["a", "b"]
    with pytest.raises(AocError, match="part1"):
        run_part(mod, "x", 1)


def test_run_day_end_to_end(tmp_path):
    path, _ = create_solution(2024, 5, tmp_path)
    path.write_text("def part1(d):\n    return int(d)\n\ndef part2(d):\n    pass\n")
    input_path(2024, 5, root=tmp_path).parent.mkdir(parents=True)
    input_path(2024, 5, root=tmp_path).write_text("41\n")
    out = []
    res = run_day(2024, 5, root=tmp_path, out=out.append)
    assert res == {1: 41, 2: None}
    assert "not implemented" in out[-1]


def test_run_day_missing_or_empty_input(tmp_path):
    path, _ = create_solution(2024, 5, tmp_path)
    with pytest.raises(AocError, match="not found"):
        run_day(2024, 5, root=tmp_path, out=lambda s: None)
    ex = input_path(2024, 5, example=True, root=tmp_path)
    ex.parent.mkdir(parents=True)
    ex.write_text("")
    with pytest.raises(AocError, match="empty"):
        run_day(2024, 5, example=True, root=tmp_path, out=lambda s: None)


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
