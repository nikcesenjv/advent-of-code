# Advent of Code helper

CLI that scaffolds each puzzle day, downloads your input, extracts the example,
runs your solution and submits answers - so you only write `parse`, `part1`, `part2`.

## Setup

```bash
python3.13 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env     # then edit it
```

### Getting your `session` cookie

1. Log in at <https://adventofcode.com> in your browser.
2. Open DevTools (F12 / Cmd+Opt+I) -> **Application** (Chrome) or **Storage** (Firefox) -> **Cookies** -> `https://adventofcode.com`.
3. Copy the **Value** of the cookie named `session` into `AOC_SESSION` in `.env`.
4. Set `AOC_USER_AGENT` to something that identifies you, e.g. `github.com/yourname/aoc by you@example.com`.

The cookie expires after a while (about a month); when you get an
"session cookie ... invalid or expired" error, repeat the steps above.
Treat it like a password: `.env` is git-ignored, never share it.

## Commands

`DAY` defaults to today's puzzle, `YEAR` to the current year (US/Eastern clock).

| Command | What it does |
| --- | --- |
| `python aoc.py --new` | Files for today's puzzle (December only) |
| `python aoc.py --new 5 2024` | Files for day 5 of 2024 |
| `python aoc.py --new 5 2024 --force` | Also re-download the input |
| `python aoc.py --run [DAY [YEAR]]` | Run both parts on your real input, with timings |
| `python aoc.py --run 5 2024 --example` | Run on `day05_example.txt` |
| `python aoc.py --run 5 2024 --part 2` | Run only one part |
| `python aoc.py --submit 1 [DAY [YEAR]]` | Run part 1, confirm, submit (`-y` skips the prompt) |

`--new` creates `solutions/<year>/dayXX.py` (never overwrites an existing one),
downloads `inputs/<year>/dayXX.txt` (only if not cached), extracts the example
from the puzzle page into `dayXX_example.txt` (first `<pre><code>` block - always
double-check it; if extraction fails you get an empty file to paste into) and
prints the puzzle link.

`--submit` remembers results in `.aoc_cache/submissions.json`: an already solved
part is not submitted again and an answer AoC rejected is never sent twice.
Examples can't be submitted.

## Writing a solution

```python
def parse(data: str):          # optional; default is the raw text
    return data.strip().splitlines()

def part1(data) -> int | str:  # return None (the stub's `pass`) = "not implemented yet"
    ...

def part2(data) -> int | str:
    ...
```

The runner finds the input from the file's year/day, calls `parse` and passes the
result to each part (`parse` runs fresh per part, so mutating `data` in part 1 is safe).
Helpers in `aoc_lib/utils.py`: `lines`, `ints`, `grid`, `paragraphs`, `DIRS4`, `DIRS8`, `in_bounds`.

## Debugging

- **Run one file directly**: `python solutions/2024/day05.py` - year/day come from the path.
  Flags: `--example`, `--part 1|2`, `--pdb`.
- **One part on the example**: `python solutions/2024/day05.py --example --part 1`
- **Breakpoints**: put `breakpoint()` anywhere in your code and run as above.
- **Post-mortem**: `--pdb` (also on `aoc.py --run`) drops into pdb when a part raises.
- **VS Code**: `.vscode/launch.json` has configs that debug the *currently open* solution file
  (example / real input / part 1 / part 2) - set breakpoints and press F5.
- **Tests**: `python -m pytest` (dates, day-count 25 vs 12, unlock boundary, parsing, caching, throttling).

## Rules this tool follows (AoC automation etiquette)

- **Caching**: the input is downloaded once; if the file exists the server is not contacted (only `--force` re-downloads). The puzzle page is fetched only to extract a missing example.
- **Throttling**: at least 3 seconds between requests, enforced across separate runs (`MIN_INTERVAL` in `aoc_lib/client.py`). No automatic retries.
- **User-Agent**: every request carries `AOC_USER_AGENT` with your contact; the tool refuses to run without it.
- Unlocked-only: nothing is requested for puzzles that are not unlocked yet (midnight US/Eastern = 06:00 in Slovenia) or outside the event's day range.
- Inputs and `.env` are git-ignored; please don't publish your inputs.

The event length lives in one place: `aoc_lib/dates.py` (`days_in_year`: 25 days up to 2024, 12 from 2025).
