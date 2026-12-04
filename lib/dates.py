"""Which AoC puzzles exist and when they unlock.

Puzzles unlock at midnight US/Eastern (always EST, UTC-5, in December),
i.e. 06:00 in Slovenia. All "now" parameters must be timezone-aware so
tests can inject a fixed clock.
"""

from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

from .errors import DateError

EASTERN = ZoneInfo("America/New_York")
LOCAL = ZoneInfo("Europe/Ljubljana")

FIRST_YEAR = 2015
# --- Event length: change here if AoC changes again ------------------------
LAST_YEAR_WITH_25_DAYS = 2024  # 2015-2024: 25 days, 2025+: 12 days
DAYS_LONG = 25
DAYS_SHORT = 12
# ---------------------------------------------------------------------------


def days_in_year(year: int) -> int:
    """Number of puzzles in the given year's event."""
    return DAYS_LONG if year <= LAST_YEAR_WITH_25_DAYS else DAYS_SHORT


def now_eastern(now: datetime | None = None) -> datetime:
    """Current time in US/Eastern; `now` (must be tz-aware) overrides the clock."""
    if now is None:
        return datetime.now(EASTERN)

    if now.tzinfo is None:
        raise ValueError("`now` must be timezone-aware")

    return now.astimezone(EASTERN)


def unlock_time(year: int, day: int) -> datetime:
    """Moment (US/Eastern) when the puzzle becomes available."""
    return datetime(year, 12, day, 0, 0, tzinfo=EASTERN)


def validate_puzzle(year: int, day: int, now: datetime | None = None) -> None:
    """Raise `DateError` unless (year, day) exists and is already unlocked."""
    if year < FIRST_YEAR:
        raise DateError(f"Year {year} is invalid: Advent of Code started in {FIRST_YEAR}.")

    last = days_in_year(year)
    if not 1 <= day <= last:
        raise DateError(f"Day {day} is invalid for {year}: that event has days 1-{last}.")

    unlock = unlock_time(year, day)
    if now_eastern(now) < unlock:
        local = unlock.astimezone(LOCAL)
        raise DateError(
            f"Puzzle {year} day {day} is not unlocked yet. It unlocks at "
            f"{unlock:%Y-%m-%d %H:%M} US/Eastern ({local:%Y-%m-%d %H:%M} in Slovenia)."
        )


def current_puzzle(now: datetime | None = None) -> tuple[int, int]:
    """(year, day) of today's puzzle, judged by the US/Eastern calendar."""
    eastern = now_eastern(now)
    hint = "Specify the puzzle explicitly, e.g. `--new 5 2024`."
    if eastern.month != 12:
        raise DateError(
            f"There is no puzzle today: Advent of Code runs only in December "
            f"(it is {eastern:%Y-%m-%d} US/Eastern). {hint}"
        )

    last = days_in_year(eastern.year)
    if eastern.day > last:
        raise DateError(
            f"The {eastern.year} event has only days 1-{last}, so there is no puzzle for "
            f"December {eastern.day}. {hint}"
        )

    return eastern.year, eastern.day


def resolve_puzzle(
    day: int | None, year: int | None, now: datetime | None = None
) -> tuple[int, int]:
    """Fill in missing day/year from the clock, then validate. Returns (year, day)."""
    if day is None:
        if year is not None:
            raise DateError("A year was given without a day.")

        year, day = current_puzzle(now)
    elif year is None:
        year = now_eastern(now).year

    validate_puzzle(year, day, now)

    return year, day
