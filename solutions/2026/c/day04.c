// Advent of Code 2026, day 4 - https://adventofcode.com/2026/day/4
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fprintf(stderr, ...).

#include "../../../languages/c/utils.h"

// Helper methods
static bool fits(const char *barcode, size_t length, size_t period) {
    for (size_t start = 0; start < period; start++) {
        char color = '?';
        for (size_t i = start; i < length; i += period) {
            char c = barcode[i];
            if (c == '?') continue;
            if (color != '?' && c != color) return false;
            color = c;
        }
    }
    return true;
}

static size_t shortest_period(const char *barcode) {
    size_t length = strlen(barcode);
    size_t period = 1;
    while (!fits(barcode, length, period)) period++;
    return period;
}

// Solutions
static void part1(Lines data) {
    size_t total = 0;
    for (size_t i = 0; i < data.count; i++) total += shortest_period(data.items[i]);
    printf("%zu\n", total);
}

static void part2(Lines data) {
    size_t length = 0;
    for (size_t i = 0; i < data.count; i++) length += strlen(data.items[i]);

    char *joined = grow(NULL, length + 1);
    char *end = joined;
    for (size_t i = 0; i < data.count; i++) {
        size_t width = strlen(data.items[i]);
        memcpy(end, data.items[i], width);
        end += width;
    }
    *end = '\0';

    printf("%zu\n", shortest_period(joined));
    free(joined);
}

int main(int argc, char **argv) {
    return run(argc, argv, part1, part2);
}
