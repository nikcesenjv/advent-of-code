// Advent of Code 2026, day 2 - https://adventofcode.com/2026/day/2
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fprintf(stderr, ...).

#include "../../../languages/c/utils.h"

static const char *ORDER = "roygbv";

// Helper methods

// Solutions
static void part1(Lines data) {
    long position = 0, total = 0;
    for (const char *color = data.items[0]; *color; color++) {
        long target = strchr(ORDER, *color) - ORDER;
        total += (target - position + 5) % 6 + 1;
        position = target;
    }
    printf("%ld\n", total);
}

static void part2(Lines data) {
    int best = 1;
    while (best < 6 && !strchr(data.items[0], ORDER[best])) best++;
    printf("%zu\n", 6 * strlen(data.items[0]) - (size_t)(6 - best));
}

int main(int argc, char **argv) {
    return run(argc, argv, part1, part2);
}
