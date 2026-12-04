// Small parsing helpers for puzzle inputs (C twin of languages/python/utils.py).
#ifndef AOC_UTILS_H
#define AOC_UTILS_H

#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// {row, col} offsets
static const int DIRS4[4][2] = {{-1, 0}, {0, 1}, {1, 0}, {0, -1}}; // up, right, down, left
static const int DIRS8[8][2] = {{-1, 0}, {0, 1}, {1, 0}, {0, -1}, {-1, 1}, {1, 1}, {1, -1}, {-1, -1}};

// Lines of the input; also a grid of characters, indexed g.items[row][col].
typedef struct {
    char **items;
    size_t count;
} Lines;

static inline void *grow(void *memory, size_t size) {
    void *result = realloc(memory, size);
    if (!result) {
        fputs("out of memory\n", stderr);
        exit(1);
    }
    return result;
}

// The whole of stdin as one string.
static inline char *read_input(void) {
    size_t size = 0, capacity = 1 << 16;
    char *text = grow(NULL, capacity);
    size_t n;
    while ((n = fread(text + size, 1, capacity - size - 1, stdin)) > 0) {
        size += n;
        if (capacity - size < 2) text = grow(text, capacity *= 2);
    }
    text[size] = '\0';
    return text;
}

// Non-trailing-blank lines of `data` (which is split in place).
static inline Lines lines(char *data) {
    while (*data == '\n' || *data == '\r') data++;
    size_t length = strlen(data);
    while (length && (data[length - 1] == '\n' || data[length - 1] == '\r')) data[--length] = '\0';

    Lines result = {NULL, 0};
    for (char *start = data; start;) {
        char *end = strchr(start, '\n');
        if (end) *end = '\0';
        size_t width = strlen(start);
        if (width && start[width - 1] == '\r') start[width - 1] = '\0';
        result.items = grow(result.items, (result.count + 1) * sizeof *result.items);
        result.items[result.count++] = start;
        start = end ? end + 1 : NULL;
    }
    return result;
}

// Writes up to `max` (possibly negative) integers found in `text` to `out`; returns how many.
static inline size_t ints(const char *text, long long *out, size_t max) {
    size_t count = 0;
    while (*text && count < max) {
        if (isdigit((unsigned char)*text) || (*text == '-' && isdigit((unsigned char)text[1]))) {
            char *end;
            out[count++] = strtoll(text, &end, 10);
            text = end;
        } else {
            text++;
        }
    }
    return count;
}

// True if (row, col) lies inside the rectangular grid `g`.
static inline bool in_bounds(Lines g, long row, long col) {
    return row >= 0 && (size_t)row < g.count && col >= 0 && (size_t)col < strlen(g.items[0]);
}

typedef void (*Part)(Lines data);

// Reads the input and runs the requested part, which prints its answer.
static inline int run(int argc, char **argv, Part part1, Part part2) {
    Lines data = lines(read_input());
    (argc > 1 && strcmp(argv[1], "2") == 0 ? part2 : part1)(data);
    return 0;
}

#endif
