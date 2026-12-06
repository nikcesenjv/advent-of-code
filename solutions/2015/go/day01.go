//go:build ignore

// Advent of Code 2015, day 1 - https://adventofcode.com/2015/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug to os.Stderr.
// (The build tag above stops editors treating all days as one package.)

package main

import utils "aoc/languages/go" // Lines, Ints, Grid, Paragraphs, InBounds, DIRS4, DIRS8

func parse(data string) []string {
	return utils.Lines(data)
}

// Helper methods

// Solutions
func part1(data []string) any {
	floor := 0
	for _, char := range data[0] {
		if char == '(' {
			floor++
		} else {
			floor--
		}
	}
	return floor
}

func part2(data []string) any {
	floor := 0
	for position, char := range data[0] {
		if char == '(' {
			floor++
		} else {
			floor--
		}
		if floor < 0 {
			return position + 1
		}
	}
	return nil
}

func main() {
	utils.Run(parse, part1, part2)
}
