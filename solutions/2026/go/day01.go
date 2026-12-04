//go:build ignore

// Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug to os.Stderr.
// (The build tag above stops editors treating all days as one package.)

package main

import (
	"slices"

	utils "aoc/languages/go" // Lines, Ints, Grid, Paragraphs, InBounds, DIRS4, DIRS8
)

func parse(data string) []int {
	return utils.Ints(data)
}

// Helper methods
func top3Product(numbers []int, mostCommon bool) int {
	counts := map[int]int{}

	var ids []int
	for _, id := range numbers {
		if counts[id] == 0 {
			ids = append(ids, id)
		}

		counts[id]++
	}

	slices.SortStableFunc(ids, func(a, b int) int {
		if mostCommon {
			return counts[b] - counts[a]
		}
		return counts[a] - counts[b]
	})

	product := 1
	for _, id := range ids[:min(3, len(ids))] {
		product *= id
	}

	return product
}

// Solutions
func part1(data []int) any {
	return top3Product(data, true)
}

func part2(data []int) any {
	return top3Product(data, false)
}

func main() {
	utils.Run(parse, part1, part2)
}
