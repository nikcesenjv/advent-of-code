"""Finds the languages: every `languages/<folder>/language.toml` is one language.

A language folder holds everything about it: `Dockerfile` (its container),
`language.toml` (how to build and run), `template.<ext>.tmpl` (new solutions)
and its helpers. Adding a language needs no change to this code.

Contract for every solution: the puzzle input arrives on stdin, the part number
(1 or 2) is the argument, and stdout carries only the answer (nothing = not
implemented). Debug output goes to stderr.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path
from string import Template

from .errors import AocError
from .paths import ROOT, day_name

PYTHON = "py"  # the default language


@dataclass(frozen=True)
class Language:
    home: Path              # languages/<folder>
    key: str                # --lang value
    ext: str
    run: str                # shell command; {src} = solution file, {out} = build result
    build: str = ""         # optional compile step
    check: str = ""         # CI compile check for languages without a build step
    mounts: tuple[str, ...] = ()  # extra project files the container needs

    @property
    def folder(self) -> str:
        return self.home.name

    def solution_path(self, year: int, day: int, root: Path = ROOT) -> Path:
        """`solutions/<year>/<folder>/dayXX.<ext>`."""
        return root / "solutions" / str(year) / self.folder / f"{day_name(day)}.{self.ext}"

    def template(self) -> Template:
        """Placeholders: $year, $day, $day2, $url."""
        return Template((self.home / f"template.{self.ext}.tmpl").read_text(encoding="utf-8"))


def discover(root: Path = ROOT) -> dict[str, Language]:
    found = {}
    for config in sorted(root.glob("languages/*/language.toml")):
        options = tomllib.loads(config.read_text(encoding="utf-8"))
        options.setdefault("key", config.parent.name)
        options["mounts"] = tuple(options.get("mounts", ()))
        found[options["key"]] = Language(home=config.parent, **options)

    return found


LANGUAGES = discover()
CHOICES = tuple(sorted(LANGUAGES, key=lambda key: (key != PYTHON, key)))


def get_language(key: str) -> Language:
    try:
        return LANGUAGES[key]

    except KeyError:
        raise AocError(f"Unknown language '{key}'. Available: {', '.join(CHOICES)}.") from None
