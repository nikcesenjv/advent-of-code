# Advent of Code helper

CLI that scaffolds each puzzle day, downloads your input, extracts the example,
runs your solution and submits answers - so you only write `parse`, `part1`, `part2`.
Supports 10 languages (Python, Java, Go, JavaScript, TypeScript, Ruby, PHP, C, Rust, Bash), each in its own container.

## AI disclaimer

I write the Python solutions myself, and occasionally the Java ones. For the orchestration and to
explore agentic workflows, I use AI, including to rewrite the solutions into the other languages.

**Where the project is heading:** I write a solution once, an AI agent ports it to the other languages,
and each port is accepted only if its answers match the Python ones. This is an idea for the next
steps, not an automated pipeline yet.

## Architecture

```mermaid
flowchart LR
  you([aoc.py<br>orchestrator]) -->|input on stdin| lang[one container per language<br>py, java, go, js, ts, rb, php, c, rust, bash]
  lang -->|answer on stdout| you
  you <-->|only the orchestrator| aoc[(adventofcode.com)]
```

- **One language = one folder = one container.** `languages/<name>/` holds its `Dockerfile`, config,
  template and helpers.
- **One contract:** input on stdin, part number as the argument, only the answer on stdout.
- **Isolation:** each run is a throwaway container without network; it sees `solutions/` and its own
  language folder, read-only. `.env` and the session cookie never reach it.
- **CI** (`.github/workflows/ci.yml`): unit tests, the orchestrator container, and one parallel job
  per language (the list is read from `languages/`) that builds its container, runs it on made-up
  input (`ci/smoke.py`) and compiles its solutions (`ci/check_solutions.py`).
- **No Kubernetes, on purpose:** containers are short-lived, run one at a time on one machine and
  have no network, so there is nothing for a cluster to manage.

```text
aoc.py                    CLI (orchestrator)
lib/                      shared code: AoC client, scaffolding, registry, runner, dates, state
languages/<name>/         Dockerfile, language.toml, template.<ext>.tmpl, helpers
solutions/<year>/<name>/  your solutions
inputs/<year>/            puzzle inputs and examples (git-ignored)
Dockerfile, compose.yaml  the orchestrator itself, for use without local Python
ci/, tests/
```

## Running with Docker only (no local Python)

Needs Docker Desktop (or Docker Engine with Compose). Run everything from the project root.

```bash
cp .env.example .env     # then edit it, see below
docker compose build
```

| Command | What it does |
| --- | --- |
| `docker compose run --rm aoc --new 3` | Scaffold a day |
| `docker compose run --rm aoc --run 3 --lang go` | Run a solution |
| `docker compose run --rm aoc --submit 1 3` | Submit |
| `docker compose run --rm test` | Tests |

- The project folder is mounted into the container, so solutions, inputs, `.env` and the
  submission log stay on your machine.
- Rebuild (`docker compose build`) after changing the requirements.
- `aoc` mounts the Docker socket to start the language containers. That gives it full control
  of Docker on your machine.
- Tested on macOS. On Linux, files created by the container are owned by root. On Windows, use WSL2.

## Setup

Running solutions needs Docker Desktop. For the CLI on your machine:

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

`--new` creates `solutions/<year>/python/dayXX.py` (or a file for each language listed with
`--lang`; existing files are never overwritten),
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

`parse` runs fresh per part, so mutating `data` in part 1 is safe. Python helpers are in
`languages/python/utils.py`: `lines`, `ints`, `grid`, `paragraphs`, `DIRS4`, `DIRS8`, `in_bounds`.
The other templates follow the same idea, with helpers next to each template:

| `--lang` | Folder | Helpers | Debug output |
| --- | --- | --- | --- |
| `py` | `python` | `utils.py` | `print` |
| `java` | `java` | `Utils.java` | `System.err` |
| `go` | `go` | `utils.go` (Go module `aoc`, see `go.mod`) | `os.Stderr` |
| `js` | `javascript` | `utils.js` | `console.error` |
| `ts` | `typescript` | `utils.ts` | `console.error` |
| `rb` | `ruby` | `utils.rb` | `warn` |
| `php` | `php` | `utils.php` | `fwrite(STDERR, ...)` |
| `c` | `c` | `utils.h` (`lines`, `ints`, `in_bounds`, `DIRS4/8`) | `fprintf(stderr, ...)` |
| `rust` | `rust` | `utils.rs` | `eprintln!` |
| `bash` | `bash` | `utils.sh` (`lines`, `ints`, `counter`) | `echo ... >&2` |

Days 1 to 4 of 2026 are solved in all ten languages (`solutions/2026/*/`).

## Languages

The default is `py`; choose others with `--lang`:

```bash
python aoc.py --new 3 --lang go          # only the Go file
python aoc.py --new 3 --lang py go       # Python and Go
python aoc.py --run 3 --lang java --example
python aoc.py --submit 1 3 --lang go
```

- A container image is built from the language's `Dockerfile` on first use and rebuilt when that file
  changes. Containers have no network, so add third-party packages in the `Dockerfile`.
- Build and run times are measured inside the container.
- `--run` on the real input says whether the answer matches one already accepted through `--submit`.
- Print debug output freely in Python; in the other languages send it to stderr (see the table above).

### Adding a language

Create `languages/<name>/` - no other code changes:

1. `Dockerfile` - a Debian-based image of the language (the runner needs `bash`).
2. `language.toml` - `ext`, `run` (`{src}` = solution file, `{out}` = build result) and, for compiled
   languages, `build`. Optional: `key` (the `--lang` value), `mounts` (extra project files), `check`
   (compile check for CI in languages without `build`).
3. `template.<ext>.tmpl` - a new solution; placeholders `$year`, `$day`, `$day2`, `$url` (a literal `$` is `$$`).

## Debugging

Python solutions can also run directly on your machine (PyCharm, VS Code, terminal):

- **Run one file**: `python solutions/2024/python/day05.py` - year/day come from the path.
  Flags: `--example`, `--part 1|2`, `--pdb`.
- **Breakpoints**: set them in your editor, or put `breakpoint()` in the code and run the file directly.
- **Post-mortem**: `--pdb` (also on `aoc.py --run`, which then runs Python locally) drops into pdb when a part raises.
- **VS Code**: `.vscode/launch.json` debugs the currently open solution file.
- **Tests**: `python -m pytest`.

## Rules this tool follows (AoC automation etiquette)

- **Caching**: the input is downloaded once; if the file exists the server is not contacted (only `--force` re-downloads). The puzzle page is fetched only to extract a missing example.
- **Throttling**: at least 3 seconds between requests, enforced across separate runs (`MIN_INTERVAL` in `lib/client.py`). No automatic retries.
- **User-Agent**: every request carries `AOC_USER_AGENT` with your contact; the tool refuses to run without it.
- Unlocked-only: nothing is requested for puzzles that are not unlocked yet (midnight US/Eastern = 06:00 in Slovenia) or outside the event's day range.
- Inputs and `.env` are git-ignored; please don't publish your inputs.

The event length lives in one place: `lib/dates.py` (`days_in_year`: 25 days up to 2024, 12 from 2025).
