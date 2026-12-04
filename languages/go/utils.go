// Package utils holds small parsing helpers for puzzle inputs (Go twin of languages/python/utils.py).
package utils

import (
	"fmt"
	"io"
	"os"
	"regexp"
	"strconv"
	"strings"
)

// Point is a (row, col) position or offset.
type Point struct{ Row, Col int }

var (
	DIRS4 = []Point{{-1, 0}, {0, 1}, {1, 0}, {0, -1}} // up, right, down, left
	DIRS8 = []Point{{-1, 0}, {0, 1}, {1, 0}, {0, -1}, {-1, 1}, {1, 1}, {1, -1}, {-1, -1}}
)

var number = regexp.MustCompile(`-?\d+`)

func normalize(data string) string {
	return strings.Trim(strings.ReplaceAll(data, "\r\n", "\n"), "\n")
}

// Lines returns the non-trailing-blank lines of the input.
func Lines(data string) []string {
	return strings.Split(normalize(data), "\n")
}

// Ints returns all (possibly negative) integers found in text.
func Ints(text string) []int {
	var result []int
	for _, match := range number.FindAllString(text, -1) {
		n, err := strconv.Atoi(match)
		if err != nil {
			panic(err)
		}
		result = append(result, n)
	}
	return result
}

// Grid returns the input as a 2D slice of characters, indexed g[row][col].
func Grid(data string) [][]rune {
	var result [][]rune
	for _, line := range Lines(data) {
		result = append(result, []rune(line))
	}
	return result
}

// Paragraphs returns the blocks separated by blank lines.
func Paragraphs(data string) []string {
	return strings.Split(normalize(data), "\n\n")
}

// InBounds reports whether (row, col) lies inside the rectangular grid g.
func InBounds[T any](g [][]T, row, col int) bool {
	return row >= 0 && row < len(g) && col >= 0 && col < len(g[0])
}

// Run reads the input, parses it and prints the requested part's answer (nil = not implemented).
func Run[T any](parse func(string) T, part1, part2 func(T) any) {
	input, err := io.ReadAll(os.Stdin)
	if err != nil {
		panic(err)
	}

	part := part1
	if len(os.Args) > 1 && os.Args[1] == "2" {
		part = part2
	}
	if answer := part(parse(string(input))); answer != nil {
		fmt.Println(answer)
	}
}
