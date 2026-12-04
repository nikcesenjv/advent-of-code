//go:build ignore

// Advent of Code 2026, day 4 - https://adventofcode.com/2026/day/4
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug to os.Stderr.
// (The build tag above stops editors treating all days as one package.)

package main

import (
	"strings"

	utils "aoc/languages/go" // Lines, Ints, Grid, Paragraphs, InBounds, DIRS4, DIRS8
)

func parse(data string) []string {
	return utils.Lines(data)
}

// Helper methods
func fits(barcode string, period int) bool {
	for start := 0; start < period; start++ {
		color := byte('?')
		for i := start; i < len(barcode); i += period {
			c := barcode[i]
			if c == '?' {
				continue
			}
			if color != '?' && c != color {
				return false
			}
			color = c
		}
	}
	return true
}

func shortestPeriod(barcode string) int {
	period := 1
	for !fits(barcode, period) {
		period++
	}
	return period
}

// Solutions
func part1(data []string) any {
	total := 0
	for _, barcode := range data {
		total += shortestPeriod(barcode)
	}
	return total
}

func part2(data []string) any {
	return shortestPeriod(strings.Join(data, ""))
}

func main() {
	utils.Run(parse, part1, part2)
}
