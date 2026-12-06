// Advent of Code 2015, day 1 - https://adventofcode.com/2015/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with console.error.

import { lines, run, type Answer } from "../../../languages/typescript/utils.ts"; // also ints, counter, grid, paragraphs, inBounds, DIRS4, DIRS8

function parse(data: string): string[] {
  return lines(data);
}

// Helper methods

// Solutions
function part1(data: string[]): Answer {
  let floor = 0;
  for (const char of data[0]) floor += char === "(" ? 1 : -1;
  return floor;
}

function part2(data: string[]): Answer {
  let floor = 0;
  const line = data[0];
  for (let i = 0; i < line.length; i++) {
    floor += line[i] === "(" ? 1 : -1;
    if (floor < 0) return i + 1;
  }
  return null;
}

run(parse, part1, part2);
