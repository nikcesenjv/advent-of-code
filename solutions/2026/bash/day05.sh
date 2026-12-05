#!/usr/bin/env bash
# Advent of Code 2026, day 5 - https://adventofcode.com/2026/day/5
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with echo ... >&2.

set -euo pipefail
source "$(dirname "$0")/../../../languages/bash/utils.sh" # lines, ints, counter, run

parse() {
  lines | sed -e 's/^\[//' -e 's/\]$//' -e 's/\] \[/\n/g'
}

# Helper methods
press() {
  local value=$1 button=$2 old new text
  case "$button" in
    oct) printf '%d' "$(printf '%o' "$value")" ;;
    bksp) echo $((value / 10)) ;;
    \**) echo $((value * ${button:1})) ;;
    /*) echo $((value / ${button:1})) ;;
    *"->"*)
      old=${button%%->*}
      new=${button#*->}
      text=${value//"$old"/"$new"}
      echo $((10#${text:-0}))
      ;;
    *) echo $((10#$value$button)) ;;
  esac
}

reachable() {
  local presses=$1 limit=$2 value button result
  local -a buttons frontier next
  local -A seen pressed
  mapfile -t buttons
  seen[0]=1
  frontier=(0)

  while ((${#frontier[@]} > 0 && presses != 0)); do
    pressed=()
    for value in "${frontier[@]}"; do
      for button in "${buttons[@]}"; do
        result=$(press "$value" "$button")
        pressed[$result]=1
      done
    done

    next=()
    for value in "${!pressed[@]}"; do
      if [[ -z ${seen[$value]:-} ]] && ((value <= limit)); then
        next+=("$value")
      fi
    done
    for value in "${next[@]}"; do seen[$value]=1; done
    frontier=("${next[@]}")
    presses=$((presses - 1))
  done

  local total=0
  for value in "${!seen[@]}"; do total=$((total + value)); done
  echo "$total"
}

# Solutions: the parsed input is on stdin (printing nothing = not implemented)
part1() {
  reachable 3 9223372036854775807
}

part2() {
  reachable -1 9999
}

run "$@"
