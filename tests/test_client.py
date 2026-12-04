from types import SimpleNamespace

import pytest
import requests

from lib.client import AocClient, SubmitStatus, parse_submit_response
from lib.errors import AuthError, ConfigError, HttpError, NetworkError


def page(msg: str) -> str:
    return f"<html><body><main><article><p>{msg}</p></article></main></body></html>"


def test_parse_correct():
    r = parse_submit_response(page("That's the right answer! <a>[Continue]</a>"))
    assert r.status is SubmitStatus.CORRECT


def test_parse_wrong_with_hint():
    r = parse_submit_response(page("That's not the right answer; your answer is too low."))
    assert (r.status, r.hint) == (SubmitStatus.WRONG, "too low")


def test_parse_wrong_without_hint():
    assert parse_submit_response(page("That's not the right answer.")).hint is None


def test_parse_too_recent_with_wait():
    r = parse_submit_response(
        page("You gave an answer too recently; You have 4m 12s left to wait.")
    )
    assert (r.status, r.wait_seconds) == (SubmitStatus.TOO_RECENT, 252)


def test_parse_already_solved_and_unknown():
    r = parse_submit_response(page("You don't seem to be solving the right level.  Did you already complete it?"))
    assert r.status is SubmitStatus.ALREADY_SOLVED
    assert parse_submit_response(page("???")).status is SubmitStatus.UNKNOWN


class FakeHttp:
    def __init__(self, status=200, text="hello"):
        self.calls = []
        self.status, self.text = status, text

    def request(self, method, url, **kw):
        self.calls.append((method, url, kw))

        return SimpleNamespace(status_code=self.status, text=self.text)


def make(http, tmp_path):
    return AocClient("sess", "github.com/x/aoc by x@example.com", http=http,
                     min_interval=0, stamp_path=tmp_path / "stamp")


def test_every_request_has_user_agent_and_cookie_and_no_redirects(tmp_path):
    http = FakeHttp()
    make(http, tmp_path).fetch_input(2024, 5)
    method, url, kw = http.calls[0]
    assert (method, url) == ("GET", "https://adventofcode.com/2024/day/5/input")
    assert kw["headers"]["User-Agent"] == "github.com/x/aoc by x@example.com"
    assert kw["cookies"] == {"session": "sess"}
    assert kw["allow_redirects"] is False


def test_submit_posts_form(tmp_path):
    http = FakeHttp(text=page("That's the right answer!"))
    r = make(http, tmp_path).submit_answer(2024, 5, 2, "42")
    method, url, kw = http.calls[0]
    assert (method, url) == ("POST", "https://adventofcode.com/2024/day/5/answer")
    assert kw["data"] == {"level": "2", "answer": "42"}
    assert r.status is SubmitStatus.CORRECT


@pytest.mark.parametrize("status,exc", [(400, AuthError), (302, AuthError), (404, HttpError), (500, HttpError)])
def test_http_errors(status, exc, tmp_path):
    with pytest.raises(exc):
        make(FakeHttp(status=status), tmp_path).fetch_input(2024, 5)


def test_no_internet(tmp_path):
    class Down:
        def request(self, *a, **k):
            raise requests.exceptions.ConnectionError()

    with pytest.raises(NetworkError, match="internet"):
        make(Down(), tmp_path).fetch_input(2024, 5)


def test_missing_credentials(monkeypatch):
    monkeypatch.setattr("lib.client.load_dotenv", lambda *a, **k: None)
    monkeypatch.delenv("AOC_SESSION", raising=False)
    monkeypatch.delenv("AOC_USER_AGENT", raising=False)
    with pytest.raises(ConfigError, match="AOC_SESSION"):
        AocClient()

    monkeypatch.setenv("AOC_SESSION", "abc")
    with pytest.raises(ConfigError, match="AOC_USER_AGENT"):
        AocClient()

    monkeypatch.setenv("AOC_USER_AGENT", "github.com/<me>/aoc by <mail>")
    with pytest.raises(ConfigError, match="placeholder"):
        AocClient()


def test_throttle_sleeps_between_requests(tmp_path, monkeypatch):
    slept = []
    monkeypatch.setattr("lib.client.time.sleep", slept.append)
    c = AocClient("s", "ua", http=FakeHttp(), min_interval=5, stamp_path=tmp_path / "stamp")
    c.fetch_input(2024, 1)  # first request: no stamp yet -> waits min_interval (capped)
    slept.clear()
    c.fetch_input(2024, 1)  # immediately after: must wait close to 5s
    assert slept and 4 < slept[0] <= 5
