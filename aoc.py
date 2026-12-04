#!/usr/bin/env python3
"""Advent of Code helper CLI: scaffold days, run solutions, submit answers."""

from __future__ import annotations

import argparse
import subprocess
import sys
from functools import cache

from lib import runner
from lib.client import AocClient, SubmitStatus
from lib.dates import resolve_puzzle
from lib.errors import AocError
from lib.paths import display
from lib.registry import CHOICES, PYTHON, get_language
from lib.scaffold import create_solution, ensure_example, ensure_input, puzzle_url
from lib.state import SubmissionLog


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="aoc.py",
        description="Advent of Code helper. DAY defaults to today, YEAR to the current year.",
        epilog="Examples: --new | --new 5 2024 | --run 5 2024 --example | --submit 1 5 2024",
    )
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--new", nargs="*", type=int, metavar="N",
                      help="scaffold files: [DAY [YEAR]]")
    mode.add_argument("--run", nargs="*", type=int, metavar="N",
                      help="run the solution: [DAY [YEAR]]")
    mode.add_argument("--submit", nargs="+", type=int, metavar="N",
                      help="submit an answer: PART(1|2) [DAY [YEAR]]")
    ap.add_argument("--lang", nargs="+", choices=CHOICES,
                    help="solution language (default: py), runs in its own container; "
                         "--new takes several")
    ap.add_argument("--example", action="store_true", help="(--run) use dayXX_example.txt")
    ap.add_argument("--part", type=int, choices=(1, 2), help="(--run) run only this part")
    ap.add_argument("--pdb", action="store_true", help="(--run) pdb post-mortem on exceptions")
    ap.add_argument("--force", action="store_true", help="(--new) re-download the input")
    ap.add_argument("-y", "--yes", action="store_true", help="(--submit) skip confirmation")

    return ap


def split_day_year(nums: list[int], max_len: int, ap: argparse.ArgumentParser, flag: str):
    if len(nums) > max_len:
        ap.error(f"{flag} takes at most {max_len} numbers")

    day = nums[0] if len(nums) > 0 else None
    year = nums[1] if len(nums) > 1 else None

    return day, year


def run_solution(lang: str, year: int, day: int, *, post_mortem: bool = False, **options) -> dict:
    """Every language runs in its own container; only --pdb runs Python on this machine."""
    language = get_language(lang)
    if not post_mortem:
        return runner.run_day(language, year, day, **options)

    if lang != PYTHON:
        raise AocError("--pdb works only with Python solutions.")

    debug_python(runner.find_solution(language, year, day), **options)

    return {}


def debug_python(path, *, example: bool = False, parts: tuple[int, ...] = (1, 2)) -> None:
    """The debugger needs your terminal, so the solution file is run directly."""
    cmd = [sys.executable, str(path), "--pdb"]
    if example:
        cmd.append("--example")
    if len(parts) == 1:
        cmd += ["--part", str(parts[0])]

    if subprocess.run(cmd).returncode != 0:
        raise AocError("The solution failed; see the output above.")


def check_answers(year: int, day: int, results: dict, log: SubmissionLog) -> None:
    """Compare answers on the real input with those AoC has already accepted."""
    for part, answer in results.items():
        correct = log.correct_answer(year, day, part)
        if answer is None or correct is None:
            continue

        matches = str(answer).strip() == correct
        print(f"Part {part} {'matches' if matches else 'DIFFERS from'} the accepted answer ({correct}).")


def cmd_new(day: int | None, year: int | None, force: bool, langs: list[str] | None = None) -> int:
    year, day = resolve_puzzle(day, year)
    url = puzzle_url(year, day)

    for key in dict.fromkeys(langs or [PYTHON]):  # keeps order, drops repeats
        path, created = create_solution(year, day, lang=key)
        print(f"{'Created' if created else 'Kept':<11}{display(path)}")

    @cache
    def get_client() -> AocClient:
        return AocClient()

    try:
        in_path, downloaded = ensure_input(get_client, year, day, force)

    except AocError as e:
        print(f"error: {e}", file=sys.stderr)
        print(f"Puzzle: {url}")
        return 1

    print(f"{'Downloaded' if downloaded else 'Cached':<11}{display(in_path)}")

    ex_path, status = ensure_example(get_client, year, day)
    if status == "empty":
        print(f"warning: could not extract an example; created empty {display(ex_path)} "
              "- paste it manually.", file=sys.stderr)
    else:
        label = "Extracted" if status == "extracted" else "Cached"
        note = " (first <pre> block - verify it is the example)" if status == "extracted" else ""
        print(f"{label:<11}{display(ex_path)}{note}")

    print(f"Puzzle: {url}")

    return 0


def cmd_run(day, year, example: bool, part: int | None, pdb_flag: bool, lang: str = PYTHON) -> int:
    year, day = resolve_puzzle(day, year)
    results = run_solution(lang, year, day, example=example, parts=(part,) if part else (1, 2),
                           post_mortem=pdb_flag)
    if not example:
        check_answers(year, day, results, SubmissionLog())

    return 0


def cmd_submit(level: int, day, year, assume_yes: bool, lang: str = PYTHON) -> int:
    if level not in (1, 2):
        raise AocError("Part must be 1 or 2.")

    year, day = resolve_puzzle(day, year)
    log = SubmissionLog()

    solved = log.correct_answer(year, day, level)
    if solved is not None:
        print(f"Part {level} of {year} day {day} is already solved locally (answer: {solved}).")
        return 0

    answer = run_solution(lang, year, day, parts=(level,))[level]
    if answer is None:
        raise AocError(f"Part {level} produced no answer - nothing to submit.")

    answer = str(answer).strip()

    rejected = log.wrong_hint(year, day, level, answer)
    if rejected is not None:
        raise AocError(
            f"{answer!r} was already rejected for part {level}"
            + (f" ({rejected})" if rejected else "") + ". Not submitting it again."
        )

    if not assume_yes:
        try:
            reply = input(f"Submit {answer!r} for {year} day {day} part {level}? [y/N] ")

        except EOFError:
            reply = ""

        if reply.strip().lower() not in ("y", "yes"):
            print("Aborted.")
            return 1

    result = AocClient().submit_answer(year, day, level, answer)
    if result.status is SubmitStatus.CORRECT:
        log.record_correct(year, day, level, answer)
        print(f"Correct! Part {level} solved.")
        if level == 1:
            print(f"Part 2 is now available: {puzzle_url(year, day)}")

        return 0

    if result.status is SubmitStatus.WRONG:
        log.record_wrong(year, day, level, answer, result.hint)
        print(f"Wrong answer{f' ({result.hint})' if result.hint else ''}. Saved locally.")
        return 1

    if result.status is SubmitStatus.TOO_RECENT:
        wait = f" Wait {result.wait_seconds}s." if result.wait_seconds is not None else ""
        print(f"You submitted too recently.{wait} Nothing was recorded.")
        return 1

    print(f"Server said: {result.message}")  # already solved / unrecognised response

    return 1


def single_language(langs: list[str] | None, ap: argparse.ArgumentParser) -> str:
    if langs and len(langs) > 1:
        ap.error("--run and --submit take only one --lang")

    return langs[0] if langs else PYTHON


def main(argv: list[str] | None = None) -> int:
    ap = build_parser()
    args = ap.parse_args(argv)
    try:
        if args.new is not None:
            day, year = split_day_year(args.new, 2, ap, "--new")
            return cmd_new(day, year, args.force, args.lang)

        if args.run is not None:
            day, year = split_day_year(args.run, 2, ap, "--run")
            return cmd_run(day, year, args.example, args.part, args.pdb, single_language(args.lang, ap))

        if args.example:
            ap.error("--example only works with --run (answers are never submitted from examples)")

        level, *rest = args.submit
        day, year = split_day_year(rest, 2, ap, "--submit PART")
        return cmd_submit(level, day, year, args.yes, single_language(args.lang, ap))

    except AocError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
