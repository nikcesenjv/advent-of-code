// Advent of Code 2015, day 1 - https://adventofcode.com/2015/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fprintf(stderr, ...).

#include "../../../languages/c/utils.h" // lines, ints, in_bounds, DIRS4, DIRS8

// Helper methods

// Solutions: print the answer with printf (printing nothing = not implemented)
static void part1(Lines data) {
    long floor = 0;
    for (char *c = data.items[0]; *c; c++) floor += *c == '(' ? 1 : -1;
    printf("%ld\n", floor);
}

static void part2(Lines data) {
    long floor = 0;
    long position = 1;
    for (char *c = data.items[0]; *c; c++, position++) {
        floor += *c == '(' ? 1 : -1;
        if (floor < 0) {
            printf("%ld\n", position);
            return;
        }
    }
}

int main(int argc, char **argv) {
    return run(argc, argv, part1, part2);
}
