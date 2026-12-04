"""Local log of submitted answers, so a known-wrong answer is never sent twice."""

from __future__ import annotations

import json
from pathlib import Path

from .paths import STATE_DIR


class SubmissionLog:
    """JSON file: {"2024-05-1": {"correct": "123" | null, "wrong": {"99": "too low"}}}."""

    def __init__(self, path: Path | None = None) -> None:
        self.path = path or STATE_DIR / "submissions.json"

    @staticmethod
    def _key(year: int, day: int, level: int) -> str:
        return f"{year}-{day:02d}-{level}"

    def _load(self) -> dict:
        try:
            return json.loads(self.path.read_text())

        except (OSError, ValueError):
            return {}

    def _entry(self, year: int, day: int, level: int) -> dict:
        return self._load().get(self._key(year, day, level), {"correct": None, "wrong": {}})

    def _save(self, data: dict) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=2, sort_keys=True))
        tmp.replace(self.path)

    def correct_answer(self, year: int, day: int, level: int) -> str | None:
        return self._entry(year, day, level)["correct"]

    def wrong_hint(self, year: int, day: int, level: int, answer: str) -> str | None:
        """None if `answer` was never rejected; otherwise the hint ('' if there was none)."""
        wrong = self._entry(year, day, level)["wrong"]

        return wrong.get(answer)

    def record_correct(self, year: int, day: int, level: int, answer: str) -> None:
        data = self._load()
        entry = data.setdefault(self._key(year, day, level), {"correct": None, "wrong": {}})
        entry["correct"] = answer
        self._save(data)

    def record_wrong(
        self, year: int, day: int, level: int, answer: str, hint: str | None = None
    ) -> None:
        data = self._load()
        entry = data.setdefault(self._key(year, day, level), {"correct": None, "wrong": {}})
        entry["wrong"][answer] = hint or ""
        self._save(data)
