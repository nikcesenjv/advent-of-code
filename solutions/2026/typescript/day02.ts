// Advent of Code 2026, day 2 - https://adventofcode.com/2026/day/2
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with console.error.

import { run, type Answer } from "../../../languages/typescript/utils.ts";

const ORDER = "roygbv";

function parse(data: string): string {
  return data.trim();
}

// Helper methods

// Solutions
function part1(data: string): Answer {
  let position = 0;
  let total = 0;
  for (const color of data) {
    const target = ORDER.indexOf(color);
    total += ((target - position + 5) % 6) + 1;
    position = target;
  }
  return total;
}

function part2(data: string): Answer {
  let best = 1;
  while (best < 6 && !data.includes(ORDER[best])) best++;
  return 6 * data.length - (6 - best);
}

run(parse, part1, part2);
