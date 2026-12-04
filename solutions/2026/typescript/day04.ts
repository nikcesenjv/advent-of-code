// Advent of Code 2026, day 4 - https://adventofcode.com/2026/day/4
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with console.error.

import { lines, run, type Answer } from "../../../languages/typescript/utils.ts";

function parse(data: string): string[] {
  return lines(data);
}

// Helper methods
function fits(barcode: string, period: number): boolean {
  for (let start = 0; start < period; start++) {
    let color = "?";
    for (let i = start; i < barcode.length; i += period) {
      const c = barcode[i];
      if (c === "?") continue;
      if (color !== "?" && c !== color) return false;
      color = c;
    }
  }
  return true;
}

function shortestPeriod(barcode: string): number {
  let period = 1;
  while (!fits(barcode, period)) period++;
  return period;
}

// Solutions
function part1(data: string[]): Answer {
  return data.reduce((total, barcode) => total + shortestPeriod(barcode), 0);
}

function part2(data: string[]): Answer {
  return shortestPeriod(data.join(""));
}

run(parse, part1, part2);
