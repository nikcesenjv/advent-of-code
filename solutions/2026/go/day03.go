//go:build ignore

// Advent of Code 2026, day 3 - https://adventofcode.com/2026/day/3
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug to os.Stderr.
// (The build tag above stops editors treating all days as one package.)

package main

import (
	"fmt"
	"io"
	"math/big"
	"math/bits"
	"os"
	"strings"
)

// rowMasks turns each row into a bitmask: bit i is set if there is a tree in column i.
func rowMasks(lines []string) []*big.Int {
	masks := make([]*big.Int, len(lines))
	for row, line := range lines {
		masks[row] = new(big.Int)
		for col, ch := range line {
			if ch == '#' {
				masks[row].SetBit(masks[row], col, 1)
			}
		}
	}
	return masks
}

func bitCount(n *big.Int) int {
	count := 0
	for _, word := range n.Bits() {
		count += bits.OnesCount(uint(word))
	}
	return count
}

func part1(lines []string) any {
	masks := rowMasks(lines)
	total := 0
	for top, upper := range masks {
		for lower := top + 1; lower < len(masks); lower++ {
			side := uint(lower - top)
			both := new(big.Int).And(upper, masks[lower]) // columns with a tree in both rows
			shifted := new(big.Int).Rsh(both, side)
			total += bitCount(both.And(both, shifted)) // ...and again `side` to the right
		}
	}
	return total
}

type point struct{ x, y int }

func part2(lines []string) any {
	var trees []point
	isTree := map[point]bool{}
	for y, line := range lines {
		for x, ch := range line {
			if ch == '#' {
				trees = append(trees, point{x, y})
				isTree[point{x, y}] = true
			}
		}
	}

	total := 0
	for _, a := range trees {
		for _, b := range trees {
			if a == b {
				continue
			}
			dx, dy := a.y-b.y, b.x-a.x // the edge a->b turned by 90 degrees
			if isTree[point{b.x + dx, b.y + dy}] && isTree[point{a.x + dx, a.y + dy}] {
				total++
			}
		}
	}
	return total / 4 // each square is found once from each of its 4 edges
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
