"""Small parsing helpers for puzzle inputs."""

from __future__ import annotations

import re
from collections import Counter

# (row, col) offsets
DIRS4 = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # up, right, down, left
DIRS8 = DIRS4 + [(-1, 1), (1, 1), (1, -1), (-1, -1)]


def lines(data: str) -> list[str]:
    """Non-trailing-blank lines of the input."""
    return data.strip("\n").splitlines()


def ints(text: str) -> list[int]:
    """All (possibly negative) integers found in `text`."""
    return [int(m) for m in re.findall(r"-?\d+", text)]


def counter(text: str) -> Counter[int]:
    """How often each integer occurs in `text`, in order of first appearance."""
    return Counter(ints(text))


def grid(data: str) -> list[list[str]]:
    """Input as a 2D list of characters, indexed `g[row][col]`."""
    return [list(line) for line in lines(data)]


def paragraphs(data: str) -> list[str]:
    """Blocks separated by blank lines."""
    return data.strip("\n").split("\n\n")


def in_bounds(g: list[list[str]], row: int, col: int) -> bool:
    """True if (row, col) lies inside the rectangular grid `g`."""
    return 0 <= row < len(g) and 0 <= col < len(g[0])
