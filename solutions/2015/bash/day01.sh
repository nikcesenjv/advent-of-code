#!/usr/bin/env bash
# Advent of Code 2015, day 1 - https://adventofcode.com/2015/day/1
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with echo ... >&2.

set -euo pipefail
source "$(dirname "$0")/../../../languages/bash/utils.sh" # lines, ints, counter, run

parse() {
  lines
}

# Helper methods

# Solutions: the parsed input is on stdin (printing nothing = not implemented)
part1() {
  local line
  read -r line
  local up=${line//[^(]/} down=${line//[^)]/}
  echo $((${#up} - ${#down}))
}

part2() {
  local line floor=0 i
  read -r line
  for ((i = 0; i < ${#line}; i++)); do
    if [[ ${line:i:1} == "(" ]]; then floor=$((floor + 1)); else floor=$((floor - 1)); fi
    if ((floor < 0)); then
      echo $((i + 1))
      return
    fi
  done
}

run "$@"
