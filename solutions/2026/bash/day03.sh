#!/usr/bin/env bash
# Advent of Code 2026, day 3 - https://adventofcode.com/2026/day/3
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with echo ... >&2.

set -euo pipefail
source "$(dirname "$0")/../../../languages/bash/utils.sh"

parse() {
  lines
}

# Helper methods
read_trees='
{ for (col = 1; col <= length($0); col++) if (substr($0, col, 1) == "#") tree[NR, col] = 1
  if (length($0) > width) width = length($0) }
'

# Solutions
part1() {
  awk "$read_trees"'
  END {
    for (top = 1; top <= NR; top++)
      for (bottom = top + 1; bottom <= NR; bottom++) {
        side = bottom - top
        for (col = 1; col + side <= width; col++)
          if (((top, col) in tree) && ((top, col + side) in tree) &&
              ((bottom, col) in tree) && ((bottom, col + side) in tree)) total++
      }
    print total + 0
  }'
}

part2() {
  awk "$read_trees"'
  END {
    for (key in tree) {
      split(key, at, SUBSEP)
      n++
      rows[n] = at[1]
      cols[n] = at[2]
    }
    for (i = 1; i <= n; i++)
      for (j = 1; j <= n; j++) {
        down = cols[j] - cols[i]
        right = rows[i] - rows[j]
        if (i != j && ((rows[j] + down, cols[j] + right) in tree) &&
            ((rows[i] + down, cols[i] + right) in tree)) total++
      }
    print total / 4
  }'
}

run "$@"
