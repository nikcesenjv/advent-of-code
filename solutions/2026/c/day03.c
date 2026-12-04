// Advent of Code 2026, day 3 - https://adventofcode.com/2026/day/3
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fprintf(stderr, ...).

#include "../../../languages/c/utils.h"

typedef struct {
    long row, col;
} Tree;

// Helper methods
static bool is_tree(Lines data, long row, long col) {
    return in_bounds(data, row, col) && data.items[row][col] == '#';
}

// Solutions
static void part1(Lines data) {
    long rows = (long)data.count, width = (long)strlen(data.items[0]), total = 0;
    for (long top = 0; top < rows; top++) {
        for (long bottom = top + 1; bottom < rows; bottom++) {
            long side = bottom - top;
            for (long col = 0; col + side < width; col++) {
                if (is_tree(data, top, col) && is_tree(data, top, col + side) &&
                    is_tree(data, bottom, col) && is_tree(data, bottom, col + side)) total++;
            }
        }
    }
    printf("%ld\n", total);
}

static void part2(Lines data) {
    long rows = (long)data.count, width = (long)strlen(data.items[0]), total = 0;
    Tree *trees = grow(NULL, (size_t)(rows * width) * sizeof *trees);
    size_t count = 0;
    for (long row = 0; row < rows; row++) {
        for (long col = 0; col < width; col++) {
            if (is_tree(data, row, col)) trees[count++] = (Tree){row, col};
        }
    }

    for (size_t i = 0; i < count; i++) {
        for (size_t j = 0; j < count; j++) {
            Tree a = trees[i], b = trees[j];
            long down = b.col - a.col, right = a.row - b.row;
            if (i != j && is_tree(data, b.row + down, b.col + right) && is_tree(data, a.row + down, a.col + right)) total++;
        }
    }
    printf("%ld\n", total / 4);
    free(trees);
}

int main(int argc, char **argv) {
    return run(argc, argv, part1, part2);
}
