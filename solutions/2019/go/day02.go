//go:build ignore

// Advent of Code 2019, day 2 - https://adventofcode.com/2019/day/2
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug to os.Stderr.
// (The build tag above stops editors treating all days as one package.)

package main

import utils "aoc/languages/go" // Lines, Ints, Grid, Paragraphs, InBounds, DIRS4, DIRS8

const (
	stop   = 99
	target = 19690720
)

func parse(data string) []int {
	return utils.Ints(data)
}

// Helper methods
func run(memory []int) int {
	pointer := 0
	for memory[pointer] != stop {
		a, b, result := memory[pointer+1], memory[pointer+2], memory[pointer+3]
		if memory[pointer] == 1 {
			memory[result] = memory[a] + memory[b]
		} else {
			memory[result] = memory[a] * memory[b]
		}
		pointer += 4
	}
	return memory[0]
}

func execute(program []int, noun, verb int) int {
	memory := append([]int(nil), program...)
	memory[1], memory[2] = noun, verb
	return run(memory)
}

// Solutions
func part1(data []int) any {
	return execute(data, 12, 2)
}

func part2(data []int) any {
	for noun := 0; noun < 100; noun++ {
		for verb := 0; verb < 100; verb++ {
			if execute(data, noun, verb) == target {
				return 100*noun + verb
			}
		}
	}
	panic("no noun and verb produce target")
}

func main() {
	utils.Run(parse, part1, part2)
}
