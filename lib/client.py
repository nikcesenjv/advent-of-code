"""HTTP access to adventofcode.com (unofficial endpoints).

Follows the automation etiquette: a descriptive User-Agent on every request,
a minimum delay between requests (persisted across CLI runs) and no retries.
Callers are responsible for caching (see scaffold.ensure_input).
"""

from __future__ import annotations

import html
import os
import re
import sys
import time
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv

from .errors import AuthError, ConfigError, HttpError, NetworkError
from .paths import ROOT, STATE_DIR

BASE_URL = "https://adventofcode.com"
MIN_INTERVAL = 3.0  # seconds between two requests to the server
TIMEOUT = 15  # seconds


class SubmitStatus(Enum):
    CORRECT = "correct"
    WRONG = "wrong"
    TOO_RECENT = "too_recent"
    ALREADY_SOLVED = "already_solved"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class SubmitResult:
    status: SubmitStatus
    message: str  # plain-text excerpt of the server's answer
    hint: str | None = None  # "too high" / "too low" when the server says so
    wait_seconds: int | None = None  # for TOO_RECENT


def _article_text(page: str) -> str:
    """Plain text of the `<article>` in an AoC response page."""
    m = re.search(r"<article>(.*?)</article>", page, re.DOTALL)
    body = m.group(1) if m else page
    text = html.unescape(re.sub(r"<[^>]+>", " ", body)).replace("’", "'")

    return re.sub(r"\s+", " ", text).strip()


def parse_submit_response(page: str) -> SubmitResult:
    """Classify the HTML returned by the /answer endpoint."""
    text = _article_text(page)
    if "That's the right answer" in text:
        return SubmitResult(SubmitStatus.CORRECT, text)

    if "That's not the right answer" in text:
        hint = "too high" if "too high" in text else "too low" if "too low" in text else None
        return SubmitResult(SubmitStatus.WRONG, text, hint=hint)

    if "You gave an answer too recently" in text:
        m = re.search(r"You have (?:(\d+)m )?(\d+)s left to wait", text)
        wait = int(m.group(1) or 0) * 60 + int(m.group(2)) if m else None
        return SubmitResult(SubmitStatus.TOO_RECENT, text, wait_seconds=wait)

    if "Did you already complete it" in text or "right level" in text:
        return SubmitResult(SubmitStatus.ALREADY_SOLVED, text)

    return SubmitResult(SubmitStatus.UNKNOWN, text)


class AocClient:
    """Thin, throttled client. Credentials come from args, env vars or `.env`."""

    def __init__(
        self,
        session: str | None = None,
        user_agent: str | None = None,
        *,
        http: Any = None,
        min_interval: float = MIN_INTERVAL,
        stamp_path: Path | None = None,
    ) -> None:
        if session is None or user_agent is None:
            load_dotenv(ROOT / ".env")  # real environment variables take precedence

        session = (session if session is not None else os.environ.get("AOC_SESSION", "")).strip()
        user_agent = (
            user_agent if user_agent is not None else os.environ.get("AOC_USER_AGENT", "")
        ).strip()
        if not session:
            raise ConfigError(
                "AOC_SESSION is not set. Copy .env.example to .env and paste your 'session' "
                "cookie from adventofcode.com (see README)."
            )

        if not user_agent or "<" in user_agent:
            raise ConfigError(
                "AOC_USER_AGENT is not set (or still contains a <placeholder>). AoC asks "
                "automated clients to identify themselves, e.g. "
                "'github.com/yourname/aoc by you@example.com'."
            )

        self._session = session
        self._user_agent = user_agent
        self._http = http if http is not None else requests.Session()
        self._min_interval = min_interval
        self._stamp = stamp_path or STATE_DIR / "last_request"

    # -- public API ---------------------------------------------------------

    def fetch_input(self, year: int, day: int) -> str:
        """Personal puzzle input (plain text, returned untouched)."""
        return self._request("GET", f"/{year}/day/{day}/input").text

    def fetch_description(self, year: int, day: int) -> str:
        """HTML of the puzzle page."""
        return self._request("GET", f"/{year}/day/{day}").text

    def submit_answer(self, year: int, day: int, level: int, answer: str) -> SubmitResult:
        """POST an answer for part `level` (1 or 2) and classify the response."""
        resp = self._request(
            "POST",
            f"/{year}/day/{day}/answer",
            data={"level": str(level), "answer": answer},
            extra_headers={"Referer": f"{BASE_URL}/{year}/day/{day}"},
        )

        return parse_submit_response(resp.text)

    # -- internals ----------------------------------------------------------

    def _throttle(self) -> None:
        try:
            last = float(self._stamp.read_text())

        except (OSError, ValueError):
            last = 0.0

        wait = min(self._min_interval - (time.time() - last), self._min_interval)
        if wait > 0:
            print(f"(throttling: waiting {wait:.1f}s before the next request)", file=sys.stderr)
            time.sleep(wait)

    def _mark_request(self) -> None:
        try:
            self._stamp.parent.mkdir(parents=True, exist_ok=True)
            self._stamp.write_text(str(time.time()))

        except OSError:
            pass  # throttling is best-effort across processes

    def _request(
        self,
        method: str,
        path: str,
        *,
        data: dict[str, str] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> Any:
        self._throttle()
        try:
            resp = self._http.request(
                method,
                BASE_URL + path,
                data=data,
                headers={"User-Agent": self._user_agent, **(extra_headers or {})},
                cookies={"session": self._session},
                timeout=TIMEOUT,
                allow_redirects=False,  # a redirect means "go log in"
            )

        except requests.exceptions.Timeout as e:
            raise NetworkError(f"Request to adventofcode.com timed out after {TIMEOUT}s.") from e

        except requests.exceptions.ConnectionError as e:
            raise NetworkError(
                "Could not reach adventofcode.com. Check your internet connection."
            ) from e

        finally:
            self._mark_request()

        self._check_status(resp)

        return resp

    @staticmethod
    def _check_status(resp: Any) -> None:
        code = resp.status_code
        if code in (301, 302, 303, 307, 308):
            raise AuthError(
                "AoC redirected to the login page: your session cookie is invalid or expired. "
                "Log in in your browser, copy a fresh 'session' cookie into .env."
            )

        if code == 400 or code in (401, 403):
            raise AuthError(
                f"AoC rejected the session cookie (HTTP {code}): it is missing, invalid or "
                "expired. Log in in your browser and copy a fresh 'session' cookie into .env."
            )

        if code == 404:
            raise HttpError(
                "AoC answered 404: the puzzle is not unlocked yet or the year/day is wrong."
            )

        if code == 429:
            raise HttpError("AoC answered 429 (too many requests). Wait a while and retry.")

        if code >= 500:
            raise HttpError(f"AoC server error (HTTP {code}). Try again later.")

        if code >= 400:
            raise HttpError(f"Unexpected HTTP {code} from adventofcode.com.")
