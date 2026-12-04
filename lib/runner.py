"""Run a solution in a throwaway container of its language.

One container per run: it compiles (if needed), then runs each part. Timing is
measured inside the container, so Docker's start-up time is not included.
The container has no network and sees only `solutions/` and its own language folder
(read-only); the input is piped through stdin, so `.env` and the session cookie never
reach it. The image is built from `languages/<folder>/Dockerfile` on first use.
"""

from __future__ import annotations

import base64
import hashlib
import shlex
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

from .errors import AocError
from .paths import ROOT, display, input_path
from .registry import Language

MARK = "@@aoc"
BINARY = "/tmp/solution"
WORKDIR = "/work"


def fmt_time(seconds: float) -> str:
    if seconds < 1e-3:
        return f"{seconds * 1e6:.0f} us"

    if seconds < 1:
        return f"{seconds * 1e3:.2f} ms"

    return f"{seconds:.2f} s"


def find_solution(lang: Language, year: int, day: int, root: Path = ROOT) -> Path:
    path = lang.solution_path(year, day, root)
    if not path.exists():
        raise AocError(
            f"{display(path, root)} does not exist. Create it with: "
            f"python aoc.py --new {day} {year} --lang {lang.key}")

    return path


def read_input(year: int, day: int, example: bool = False, root: Path = ROOT) -> str:
    path = input_path(year, day, example, root)
    if not path.exists():
        raise AocError(
            f"{display(path, root)} not found. Fetch it with: python aoc.py --new {day} {year}")

    text = path.read_text()
    if not text.strip():
        raise AocError(
            f"{display(path, root)} is empty."
            + (" Paste the puzzle's example into it." if example else ""))

    return text


def build_script(lang: Language, src: str, parts: tuple[int, ...]) -> str:
    """Bash script that reports `@@aoc <step> <microseconds> <base64 stdout>` lines."""
    fields = {"src": shlex.quote(src), "out": BINARY}
    script = [
        "set -e",
        "export LC_ALL=C",  # EPOCHREALTIME must use a '.' decimal separator
        "cat > /tmp/input",
        "now() { echo ${EPOCHREALTIME/./}; }",
    ]
    if lang.build:
        script += [
            "t=$(now)",
            f"{lang.build.format(**fields)} >&2",
            f'echo "{MARK} build $(( $(now) - t )) -"',
        ]

    for part in parts:
        script += [
            "t=$(now)",
            f"{lang.run.format(**fields)} {part} < /tmp/input > /tmp/answer",
            "d=$(( $(now) - t ))",
            f'echo "{MARK} {part} $d $(base64 -w0 /tmp/answer)"',
        ]

    return "\n".join(script)


def image_name(lang: Language) -> str:
    """Tagged with the Dockerfile's hash, so editing it triggers a rebuild."""
    digest = hashlib.sha256((lang.home / "Dockerfile").read_bytes()).hexdigest()[:12]

    return f"aoc-{lang.key}:{digest}"


def docker_command(lang: Language, script: str, root: Path = ROOT) -> list[str]:
    cmd = ["docker", "run", "--rm", "-i", "--init", "--network", "none",
           "-v", f"aoc-cache-{lang.key}:/cache", "-w", WORKDIR]
    # same layout as in the project, so imports work in the container and in your editor
    for item in ("solutions", f"languages/{lang.folder}", *lang.mounts):
        cmd += ["-v", f"{root / item}:{WORKDIR}/{item}:ro"]

    return cmd + [image_name(lang), "bash", "-c", script]


def ensure_image(lang: Language) -> None:
    """Build the language's image if it is missing (with visible progress)."""
    image = image_name(lang)
    try:
        if subprocess.run(["docker", "image", "inspect", image], capture_output=True).returncode == 0:
            return

        print(f"Building the {lang.key} container (first use) ...", flush=True)
        built = subprocess.run(["docker", "build", "-t", image, str(lang.home)])

    except FileNotFoundError:
        raise AocError("Docker is not installed (no `docker` command found).") from None

    if built.returncode != 0:
        raise AocError(f"Could not build {image}. Is Docker running?")


def parse_report(stdout: str) -> dict[str, tuple[float, str]]:
    """{step: (seconds, output)} from the script's report lines."""
    report = {}
    for line in stdout.splitlines():
        if not line.startswith(MARK + " "):
            continue

        _, step, micros, payload = (line.split(" ") + [""])[:4]
        output = "" if payload == "-" else base64.b64decode(payload).decode(errors="replace")
        report[step] = (int(micros) / 1e6, output.strip())

    return report


def run_day(
    lang: Language,
    year: int,
    day: int,
    *,
    example: bool = False,
    parts: tuple[int, ...] = (1, 2),
    root: Path = ROOT,
    out: Callable[[str], None] = print) -> dict[int, str | None]:

    """Run the requested parts in Docker and print answers + timings. Returns {part: answer}."""
    path = find_solution(lang, year, day, root)
    raw = read_input(year, day, example, root)
    src = f"{WORKDIR}/{path.relative_to(root).as_posix()}"
    ensure_image(lang)
    out(f"AoC {year} day {day:02d} [{lang.key}] ({'example' if example else 'real input'})")

    sys.stdout.flush()  # keep the header above container output when piped
    # stderr is not captured: compiler errors and debug prints go straight to the terminal
    proc = subprocess.run(
        docker_command(lang, build_script(lang, src, parts), root),
        input=raw, stdout=subprocess.PIPE, text=True, encoding="utf-8")
    report = parse_report(proc.stdout)

    if "build" in report:
        out(f"Build: {fmt_time(report['build'][0])}")

    results: dict[int, str | None] = {}
    for part in parts:
        if str(part) not in report:
            break

        seconds, answer = report[str(part)]
        if "\n" in answer:
            raise AocError(f"Part {part} printed several lines to stdout; print only the answer "
                           "and send debug output to stderr.")

        results[part] = answer or None
        if answer:
            out(f"Part {part}: {answer}    [run {fmt_time(seconds)}]")
        else:
            out(f"Part {part}: (not implemented - nothing printed)")

    if proc.returncode != 0:
        raise AocError(f"The {lang.key} solution failed in Docker (exit {proc.returncode}); "
                       "see the output above.")

    return results
