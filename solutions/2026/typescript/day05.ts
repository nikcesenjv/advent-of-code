// Advent of Code 2026, day 5 - https://adventofcode.com/2026/day/5
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with console.error.

import { lines, run, type Answer } from "../../../languages/typescript/utils.ts"; // also ints, counter, grid, paragraphs, inBounds, DIRS4, DIRS8

function parse(data: string): string[] {
  return data.trim().slice(1, -1).split("] [");
}

// Helper methods
function press(value: number, button: string): number {
  if (button === "oct") return Number(value.toString(8));
  if (button === "bksp") return Math.floor(value / 10);
  if (button.startsWith("*")) return value * Number(button.slice(1));
  if (button.startsWith("/")) return Math.floor(value / Number(button.slice(1)));
  if (button.includes("->")) {
    const [old, replacement] = button.split("->");
    return Number(String(value).replaceAll(old, replacement) || 0);
  }
  return Number(`${value}${button}`);
}

function reachable(buttons: string[], presses = Infinity, limit = Infinity): Set<number> {
  const seen = new Set<number>([0]);
  let frontier = new Set<number>([0]);

  while (frontier.size && presses > 0) {
    const pressed = new Set<number>();
    for (const value of frontier) for (const button of buttons) pressed.add(press(value, button));
    frontier = new Set([...pressed].filter((value) => !seen.has(value) && value <= limit));

    for (const value of frontier) seen.add(value);
    presses--;
  }

  return seen;
}

// Solutions
function part1(data: string[]): Answer {
  return [...reachable(data, 3)].reduce((a, b) => a + b, 0);
}

function part2(data: string[]): Answer {
  return [...reachable(data, Infinity, 9999)].reduce((a, b) => a + b, 0);
}

run(parse, part1, part2);
