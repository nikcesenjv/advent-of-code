//go:build ignore

// Advent of Code 2019, day 1 - https://adventofcode.com/2019/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug to os.Stderr.
// (The build tag above stops editors treating all days as one package.)

package main

import utils "aoc/languages/go" // Lines, Ints, Grid, Paragraphs, InBounds, DIRS4, DIRS8

func parse(data string) []string {
	return utils.Lines(data)
}

func part1(data []string) any {
	return nil
}

func part2(data []string) any {
	return nil
}

func main() {
	utils.Run(parse, part1, part2)
}
