// Advent of Code 2026, day 5 - https://adventofcode.com/2026/day/5
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with System.err.
// Helpers: Utils.lines, ints, grid, paragraphs, inBounds, DIRS4, DIRS8 (languages/java/Utils.java).

import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

class Solution {
    static List<String> parse(String data) {
        String text = data.strip();
        return List.of(text.substring(1, text.length() - 1).split("\\] \\[", -1));
    }

    // Helper methods
    static long press(long value, String button) {
        if (button.equals("oct")) return Long.parseLong(Long.toOctalString(value));
        if (button.equals("bksp")) return value / 10;
        if (button.startsWith("*")) return value * Long.parseLong(button.substring(1));
        if (button.startsWith("/")) return value / Long.parseLong(button.substring(1));
        if (button.contains("->")) {
            String[] parts = button.split("->", 2);
            String replaced = Long.toString(value).replace(parts[0], parts[1]);
            return replaced.isEmpty() ? 0 : Long.parseLong(replaced);
        }
        return Long.parseLong(value + button);
    }

    static Set<Long> reachable(List<String> buttons, long presses, long limit) {
        Set<Long> seen = new HashSet<>(Set.of(0L));
        List<Long> frontier = List.of(0L);

        while (!frontier.isEmpty() && presses > 0) {
            Set<Long> pressed = new HashSet<>();
            for (long value : frontier) {
                for (String button : buttons) pressed.add(press(value, button));
            }

            frontier = new ArrayList<>();
            for (long value : pressed) {
                if (!seen.contains(value) && value <= limit) frontier.add(value);
            }

            seen.addAll(frontier);
            presses--;
        }

        return seen;
    }

    static long total(Set<Long> values) {
        long sum = 0;
        for (long value : values) sum += value;
        return sum;
    }

    // Solutions
    static Object part1(List<String> data) {
        return total(reachable(data, 3, Long.MAX_VALUE));
    }

    static Object part2(List<String> data) {
        return total(reachable(data, Long.MAX_VALUE, 9999));
    }

    public static void main(String[] args) throws Exception {
        Utils.run(args, Solution::parse, Solution::part1, Solution::part2);
    }
}
