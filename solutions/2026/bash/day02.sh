#!/usr/bin/env bash
# Advent of Code 2026, day 2 - https://adventofcode.com/2026/day/2
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with echo ... >&2.

set -euo pipefail
source "$(dirname "$0")/../../../languages/bash/utils.sh"

order=roygbv

parse() {
  lines
}

# Helper methods

# Solutions
part1() {
  local data position=0 total=0 i before target
  read -r data

  for ((i = 0; i < ${#data}; i++)); do
    before=${order%%"${data:i:1}"*}
    target=${#before}
    total=$((total + (target - position + 5) % 6 + 1))
    position=$target
  done

  echo "$total"
}

part2() {
  local data best=1
  read -r data

  while ((best < 6)) && [[ $data != *"${order:best:1}"* ]]; do
    best=$((best + 1))
  done

  echo $((6 * ${#data} - (6 - best)))
}

run "$@"
