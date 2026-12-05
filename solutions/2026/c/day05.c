// Advent of Code 2026, day 5 - https://adventofcode.com/2026/day/5
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fprintf(stderr, ...).

#include "../../../languages/c/utils.h" // lines, ints, in_bounds, DIRS4, DIRS8

#include <limits.h>

typedef struct {
    long long *items;
    size_t count, capacity;
} Set;

static bool set_has(const Set *set, long long value) {
    if (!set->capacity) return false;
    size_t i = (size_t)value * 11400714819323198485ull % set->capacity;
    while (set->items[i] != LLONG_MIN) {
        if (set->items[i] == value) return true;
        i = (i + 1) % set->capacity;
    }
    return false;
}

static void set_add(Set *set, long long value);

static void set_grow(Set *set) {
    Set bigger = {NULL, 0, set->capacity ? set->capacity * 2 : 64};
    bigger.items = grow(NULL, bigger.capacity * sizeof *bigger.items);
    for (size_t i = 0; i < bigger.capacity; i++) bigger.items[i] = LLONG_MIN;
    for (size_t i = 0; i < set->capacity; i++) {
        if (set->items[i] != LLONG_MIN) set_add(&bigger, set->items[i]);
    }
    free(set->items);
    *set = bigger;
}

static void set_add(Set *set, long long value) {
    if ((set->count + 1) * 2 > set->capacity) set_grow(set);
    size_t i = (size_t)value * 11400714819323198485ull % set->capacity;
    while (set->items[i] != LLONG_MIN) {
        if (set->items[i] == value) return;
        i = (i + 1) % set->capacity;
    }
    set->items[i] = value;
    set->count++;
}

// Helper methods
static long long press(long long value, const char *button) {
    char text[256], result[256];
    if (strcmp(button, "oct") == 0) {
        snprintf(text, sizeof text, "%llo", (unsigned long long)value);
        return strtoll(text, NULL, 10);
    }
    if (strcmp(button, "bksp") == 0) return value / 10;
    if (button[0] == '*') return value * atoll(button + 1);
    if (button[0] == '/') return value / atoll(button + 1);

    snprintf(text, sizeof text, "%lld", value);
    const char *arrow = strstr(button, "->");
    if (arrow) {
        size_t old_length = (size_t)(arrow - button);
        const char *new_text = arrow + 2;
        size_t out = 0;
        for (const char *p = text; *p;) {
            if (old_length && strncmp(p, button, old_length) == 0) {
                size_t n = strlen(new_text);
                memcpy(result + out, new_text, n);
                out += n;
                p += old_length;
            } else {
                result[out++] = *p++;
            }
        }
        result[out] = '\0';
        return strtoll(result, NULL, 10);
    }

    snprintf(result, sizeof result, "%lld%s", value, button);
    return strtoll(result, NULL, 10);
}

static char **parse_buttons(char *line, size_t *count) {
    size_t length = strlen(line);
    line[length - 1] = '\0';
    line++;

    char **buttons = NULL;
    *count = 0;
    for (char *start = line; start;) {
        char *end = strstr(start, "] [");
        if (end) *end = '\0';
        buttons = grow(buttons, (*count + 1) * sizeof *buttons);
        buttons[(*count)++] = start;
        start = end ? end + 3 : NULL;
    }
    return buttons;
}

static long long reachable_total(Lines data, long long presses, long long limit) {
    size_t count;
    char **buttons = parse_buttons(data.items[0], &count);

    Set seen = {NULL, 0, 0};
    set_add(&seen, 0);
    long long *frontier = grow(NULL, sizeof *frontier);
    size_t frontier_size = 1;
    frontier[0] = 0;
    long long total = 0;

    while (frontier_size && presses > 0) {
        Set pressed = {NULL, 0, 0};
        for (size_t i = 0; i < frontier_size; i++) {
            for (size_t j = 0; j < count; j++) set_add(&pressed, press(frontier[i], buttons[j]));
        }

        frontier_size = 0;
        for (size_t i = 0; i < pressed.capacity; i++) {
            long long value = pressed.items[i];
            if (value == LLONG_MIN || set_has(&seen, value) || value > limit) continue;
            frontier = grow(frontier, (frontier_size + 1) * sizeof *frontier);
            frontier[frontier_size++] = value;
        }
        for (size_t i = 0; i < frontier_size; i++) set_add(&seen, frontier[i]);

        free(pressed.items);
        presses--;
    }

    for (size_t i = 0; i < seen.capacity; i++) {
        if (seen.items[i] != LLONG_MIN) total += seen.items[i];
    }
    free(seen.items);
    free(frontier);
    free(buttons);
    return total;
}

// Solutions: print the answer with printf (printing nothing = not implemented)
static void part1(Lines data) {
    printf("%lld\n", reachable_total(data, 3, LLONG_MAX));
}

static void part2(Lines data) {
    printf("%lld\n", reachable_total(data, LLONG_MAX, 9999));
}

int main(int argc, char **argv) {
    return run(argc, argv, part1, part2);
}
