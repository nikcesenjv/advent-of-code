//go:build ignore

// Advent of Code 2026, day 5 - https://adventofcode.com/2026/day/5
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug to os.Stderr.
// (The build tag above stops editors treating all days as one package.)

package main

import (
	"math"
	"strconv"
	"strings"

	utils "aoc/languages/go" // Lines, Ints, Grid, Paragraphs, InBounds, DIRS4, DIRS8
)

func parse(data string) []string {
	data = strings.TrimSpace(data)
	return strings.Split(data[1:len(data)-1], "] [")
}

// Helper methods
func toInt(text string) int {
	number, _ := strconv.Atoi(text)
	return number
}

func press(value int, button string) int {
	switch {
	case button == "oct":
		return toInt(strconv.FormatInt(int64(value), 8))
	case button == "bksp":
		return value / 10
	case strings.HasPrefix(button, "*"):
		return value * toInt(button[1:])
	case strings.HasPrefix(button, "/"):
		return value / toInt(button[1:])
	case strings.Contains(button, "->"):
		parts := strings.SplitN(button, "->", 2)
		return toInt(strings.ReplaceAll(strconv.Itoa(value), parts[0], parts[1]))
	}
	return toInt(strconv.Itoa(value) + button)
}

func reachable(buttons []string, presses int, limit int) map[int]bool {
	seen := map[int]bool{0: true}
	frontier := []int{0}

	for len(frontier) > 0 && presses > 0 {
		pressed := map[int]bool{}
		for _, value := range frontier {
			for _, button := range buttons {
				pressed[press(value, button)] = true
			}
		}

		frontier = frontier[:0]
		for value := range pressed {
			if !seen[value] && value <= limit {
				frontier = append(frontier, value)
			}
		}
		for _, value := range frontier {
			seen[value] = true
		}
		presses--
	}

	return seen
}

func total(values map[int]bool) int {
	sum := 0
	for value := range values {
		sum += value
	}
	return sum
}

// Solutions
func part1(data []string) any {
	return total(reachable(data, 3, math.MaxInt))
}

func part2(data []string) any {
	return total(reachable(data, math.MaxInt, 9999))
}

func main() {
	utils.Run(parse, part1, part2)
}
