//go:build ignore

// Advent of Code 2026, day 2 - https://adventofcode.com/2026/day/2
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug to os.Stderr.
// (The build tag above stops editors treating all days as one package.)

package main

import (
	"fmt"
	"io"
	"os"
	"strings"
)

const order = "roygbv"

func colors(lines []string) []int {
	var result []int
	for _, ch := range strings.TrimSpace(lines[0]) {
		index := strings.IndexRune(order, ch)
		if index < 0 {
			panic(fmt.Sprintf("unknown color %q", ch))
		}
		result = append(result, index)
	}
	return result
}

// distance is the number of steps (1-6) forward from pos to target.
func distance(pos, target int) int {
	return (target-pos+5)%6 + 1
}

func part1(lines []string) any {
	pos, total := 0, 0
	for _, target := range colors(lines) {
		total += distance(pos, target)
		pos = target
	}
	return total
}

func part2(lines []string) any {
	var counts [len(order)]int
	remaining := 0
	for _, color := range colors(lines) {
		counts[color]++
		remaining++
	}

	pos, total := 0, 0
	for ; remaining > 0; remaining-- {
		// best remaining color = the one with the largest distance from pos
		best := -1
		for color, n := range counts {
			if n > 0 && (best < 0 || distance(pos, color) > distance(pos, best)) {
				best = color
			}
		}
		total += distance(pos, best)
		counts[best]--
		pos = best
	}
	return total
}

func main() {
	data, err := io.ReadAll(os.Stdin)
	if err != nil {
		panic(err)
	}
	lines := strings.Split(strings.TrimRight(string(data), "\n"), "\n")

	part := part1
	if len(os.Args) > 1 && os.Args[1] == "2" {
		part = part2
	}
	if answer := part(lines); answer != nil {
		fmt.Println(answer)
	}
}
