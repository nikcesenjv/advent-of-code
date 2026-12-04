// Advent of Code 2026, day 3 - https://adventofcode.com/2026/day/3
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with console.error.

import { lines, run, type Answer } from "../../../languages/typescript/utils.ts";

function parse(data: string): string[] {
  return lines(data);
}

// Helper methods
function isTree(data: string[], row: number, col: number): boolean {
  return data[row]?.[col] === "#";
}

// Solutions
function part1(data: string[]): Answer {
  let total = 0;
  for (let top = 0; top < data.length; top++) {
    for (let bottom = top + 1; bottom < data.length; bottom++) {
      const side = bottom - top;
      for (let col = 0; col + side < data[top].length; col++) {
        if (isTree(data, top, col) && isTree(data, top, col + side) &&
            isTree(data, bottom, col) && isTree(data, bottom, col + side)) total++;
      }
    }
  }
  return total;
}

function part2(data: string[]): Answer {
  const trees = data.flatMap((line, row) =>
    [...line].flatMap((cell, col) => (cell === "#" ? [{ row, col }] : [])));

  let total = 0;
  for (const a of trees) {
    for (const b of trees) {
      const down = b.col - a.col;
      const right = a.row - b.row;
      if (a !== b && isTree(data, b.row + down, b.col + right) && isTree(data, a.row + down, a.col + right)) total++;
    }
  }
  return total / 4;
}

run(parse, part1, part2);
