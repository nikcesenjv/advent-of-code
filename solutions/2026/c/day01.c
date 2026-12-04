// Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fprintf(stderr, ...).

#include "../../../languages/c/utils.h"

typedef struct {
    long long id;
    size_t count;
    bool used;
} Entry;

// Helper methods

// Counts every id; entries stay in the order in which the ids first appear.
static Entry *count_ids(Lines data, size_t *size) {
    Entry *entries = NULL;
    *size = 0;
    for (size_t row = 0; row < data.count; row++) {
        size_t max = strlen(data.items[row]) + 1;
        long long *found = grow(NULL, max * sizeof *found);
        size_t n = ints(data.items[row], found, max);
        for (size_t i = 0; i < n; i++) {
            size_t e = 0;
            while (e < *size && entries[e].id != found[i]) e++;
            if (e == *size) {
                entries = grow(entries, (*size + 1) * sizeof *entries);
                entries[(*size)++] = (Entry){found[i], 0, false};
            }
            entries[e].count++;
        }
        free(found);
    }
    return entries;
}

// Picks the most (or least) common id three times; on a tie the earlier one wins.
static long long top3_product(Lines data, bool most_common) {
    size_t size;
    Entry *entries = count_ids(data, &size);
    long long product = 1;
    for (int pick = 0; pick < 3; pick++) {
        Entry *best = NULL;
        for (size_t e = 0; e < size; e++) {
            Entry *entry = &entries[e];
            if (entry->used) continue;
            if (!best || (most_common ? entry->count > best->count : entry->count < best->count)) best = entry;
        }
        if (!best) break;
        best->used = true;
        product *= best->id;
    }
    free(entries);
    return product;
}

// Solutions
static void part1(Lines data) {
    printf("%lld\n", top3_product(data, true));
}

static void part2(Lines data) {
    printf("%lld\n", top3_product(data, false));
}

int main(int argc, char **argv) {
    return run(argc, argv, part1, part2);
}
