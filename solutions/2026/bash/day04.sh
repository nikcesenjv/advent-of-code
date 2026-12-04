#!/usr/bin/env bash
# Advent of Code 2026, day 4 - https://adventofcode.com/2026/day/4
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with echo ... >&2.

set -euo pipefail
source "$(dirname "$0")/../../../languages/bash/utils.sh"

parse() {
  lines
}

# Helper methods
shortest_period='
function fits(chars, n, period,    start, i, c, color) {
  for (start = 1; start <= period; start++) {
    color = "?"
    for (i = start; i <= n; i += period) {
      c = chars[i]
      if (c == "?") continue
      if (color != "?" && c != color) return 0
      color = c
    }
  }
  return 1
}

function shortest(barcode,    chars, n, i, period) {
  n = length(barcode)
  for (i = 1; i <= n; i++) chars[i] = substr(barcode, i, 1)
  period = 1
  while (!fits(chars, n, period)) period++
  return period
}
'

# Solutions
part1() {
  awk "$shortest_period"'{ total += shortest($0) } END { print total }'
}

part2() {
  awk "$shortest_period"'{ joined = joined $0 } END { print shortest(joined) }'
}

run "$@"
