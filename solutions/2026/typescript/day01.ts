// Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with console.error.

import { counter, run, type Answer } from "../../../languages/typescript/utils.ts";

type Counts = Map<number, number>;

function parse(data: string): Counts {
  return counter(data);
}

// Helper methods
function top3Product(counts: Counts, mostCommon: boolean): number {
  const sorted = [...counts].sort(([, a], [, b]) => (mostCommon ? b - a : a - b));

  return sorted.slice(0, 3).reduce((product, [id]) => product * id, 1);
}

// Solutions
function part1(data: Counts): Answer {
  return top3Product(data, true);
}

function part2(data: Counts): Answer {
  return top3Product(data, false);
}

run(parse, part1, part2);
