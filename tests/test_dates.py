from datetime import datetime, timezone

import pytest

from lib.dates import (
    current_puzzle,
    days_in_year,
    resolve_puzzle,
    unlock_time,
    validate_puzzle,
)
from lib.errors import DateError


def utc(*args) -> datetime:
    return datetime(*args, tzinfo=timezone.utc)


# --- number of days: 25 up to 2024, 12 from 2025 ---------------------------


@pytest.mark.parametrize("year,expected", [(2015, 25), (2023, 25), (2024, 25), (2025, 12), (2030, 12)])
def test_days_in_year(year, expected):
    assert days_in_year(year) == expected


LATE = utc(2031, 1, 1)  # everything is unlocked by then


def test_day_25_valid_up_to_2024_but_not_2025():
    validate_puzzle(2024, 25, LATE)
    with pytest.raises(DateError, match="days 1-12"):
        validate_puzzle(2025, 25, LATE)


def test_day_12_valid_in_2025_day_13_is_not():
    validate_puzzle(2025, 12, LATE)
    with pytest.raises(DateError, match="days 1-12"):
        validate_puzzle(2025, 13, LATE)


@pytest.mark.parametrize("day", [0, -1, 26])
def test_day_out_of_range_2024(day):
    with pytest.raises(DateError, match="days 1-25"):
        validate_puzzle(2024, day, LATE)


def test_year_before_2015_invalid():
    with pytest.raises(DateError, match="started in 2015"):
        validate_puzzle(2014, 1, LATE)


# --- unlocking: midnight US/Eastern (EST = UTC-5 in December) = 06:00 Slovenia


def test_unlock_is_0500_utc():
    assert unlock_time(2024, 5).astimezone(timezone.utc) == utc(2024, 12, 5, 5, 0)


def test_one_second_before_unlock_rejected_exactly_at_unlock_accepted():
    with pytest.raises(DateError, match="not unlocked yet"):
        validate_puzzle(2024, 5, utc(2024, 12, 5, 4, 59, 59))

    validate_puzzle(2024, 5, utc(2024, 12, 5, 5, 0, 0))


def test_unlock_error_mentions_slovenian_time():
    with pytest.raises(DateError, match="06:00 in Slovenia"):
        validate_puzzle(2024, 5, utc(2024, 12, 1))


def test_past_year_always_unlocked_future_year_never():
    validate_puzzle(2015, 25, utc(2026, 11, 30))
    with pytest.raises(DateError, match="not unlocked"):
        validate_puzzle(2027, 1, utc(2026, 11, 30))


def test_naive_datetime_rejected():
    with pytest.raises(ValueError):
        validate_puzzle(2024, 1, datetime(2025, 1, 1))


# --- "today's puzzle" -------------------------------------------------------


def test_current_puzzle_in_december():
    assert current_puzzle(utc(2024, 12, 5, 12)) == (2024, 5)


def test_current_puzzle_uses_eastern_calendar_not_utc():
    # 04:30 UTC on Dec 5 is still Dec 4 in New York
    assert current_puzzle(utc(2024, 12, 5, 4, 30)) == (2024, 4)
    assert current_puzzle(utc(2024, 12, 5, 5, 0)) == (2024, 5)


def test_current_puzzle_outside_december():
    with pytest.raises(DateError, match="only in December"):
        current_puzzle(utc(2026, 11, 30, 12))


def test_current_puzzle_after_event_end():
    assert current_puzzle(utc(2024, 12, 25, 12)) == (2024, 25)
    with pytest.raises(DateError, match="no puzzle for December 26"):
        current_puzzle(utc(2024, 12, 26, 12))

    assert current_puzzle(utc(2025, 12, 12, 12)) == (2025, 12)
    with pytest.raises(DateError, match="days 1-12"):
        current_puzzle(utc(2025, 12, 13, 12))


# --- resolve_puzzle (CLI defaults) -----------------------------------------


def test_resolve_defaults_to_today():
    assert resolve_puzzle(None, None, utc(2024, 12, 7, 12)) == (2024, 7)


def test_resolve_day_only_uses_current_year():
    assert resolve_puzzle(3, None, utc(2024, 12, 7, 12)) == (2024, 3)


def test_resolve_explicit_old_year_outside_december():
    assert resolve_puzzle(5, 2024, utc(2026, 11, 30)) == (2024, 5)


def test_resolve_day_only_outside_december_is_not_unlocked():
    with pytest.raises(DateError, match="not unlocked"):
        resolve_puzzle(5, None, utc(2026, 11, 30))


def test_resolve_year_without_day():
    with pytest.raises(DateError):
        resolve_puzzle(None, 2024, utc(2024, 12, 7))
