#!/usr/bin/env bash
# Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with echo ... >&2.

set -euo pipefail
source "$(dirname "$0")/../../../languages/bash/utils.sh"

parse() {
  counter
}

# Helper methods
top3_product() {
  local product=1 taken=0 id count

  while read -r id count; do
    if ((taken++ < 3)); then
      product=$((product * id))
    fi
  done < <(sort -s -k "2,2n$1")

  echo "$product"
}

# Solutions
part1() {
  top3_product r
}

part2() {
  top3_product ""
}

run "$@"
