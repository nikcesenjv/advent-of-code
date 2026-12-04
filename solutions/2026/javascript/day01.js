// Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with console.error.

import { counter, run } from "../../../languages/javascript/utils.js";

function parse(data) {
  return counter(data);
}

// Helper methods
function top3Product(counts, mostCommon) {
  const sorted = [...counts].sort(([, a], [, b]) => (mostCommon ? b - a : a - b));

  return sorted.slice(0, 3).reduce((product, [id]) => product * id, 1);
}

// Solutions
function part1(data) {
  return top3Product(data, true);
}

function part2(data) {
  return top3Product(data, false);
}

run(parse, part1, part2);
