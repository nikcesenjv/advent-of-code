// Small parsing helpers for puzzle inputs (TypeScript twin of languages/python/utils.py).
import { readFileSync } from "node:fs";

export type Offset = [row: number, col: number];

export const DIRS4: Offset[] = [[-1, 0], [0, 1], [1, 0], [0, -1]]; // up, right, down, left
export const DIRS8: Offset[] = [...DIRS4, [-1, 1], [1, 1], [1, -1], [-1, -1]];

const normalize = (data: string): string => data.replace(/\r\n/g, "\n").replace(/^\n+|\n+$/g, "");

/** Non-trailing-blank lines of the input. */
export const lines = (data: string): string[] => normalize(data).split("\n");

/** All (possibly negative) integers found in `text`. */
export const ints = (text: string): number[] => (text.match(/-?\d+/g) ?? []).map(Number);

/** How often each integer occurs in `text`, in order of first appearance. */
export function counter(text: string): Map<number, number> {
  const counts = new Map<number, number>();
  for (const n of ints(text)) counts.set(n, (counts.get(n) ?? 0) + 1);
  return counts;
}

/** Input as a 2D array of characters, indexed `g[row][col]`. */
export const grid = (data: string): string[][] => lines(data).map((line) => [...line]);

/** Blocks separated by blank lines. */
export const paragraphs = (data: string): string[] => normalize(data).split("\n\n");

/** True if (row, col) lies inside the rectangular grid `g`. */
export const inBounds = (g: unknown[][], row: number, col: number): boolean =>
  row >= 0 && row < g.length && col >= 0 && col < g[0].length;

export type Answer = number | bigint | string | null;

/** Read the input, parse it and print the requested part's answer (null = not implemented). */
export function run<T>(parse: (data: string) => T, part1: (data: T) => Answer, part2: (data: T) => Answer): void {
  const data = parse(readFileSync(0, "utf8"));
  const answer = (process.argv[2] === "2" ? part2 : part1)(data);
  if (answer !== null) console.log(String(answer));
}
