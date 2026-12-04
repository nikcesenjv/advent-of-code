// Advent of Code 2026, day 4 - https://adventofcode.com/2026/day/4
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with System.err.
// Helpers: Utils.lines, ints, grid, paragraphs, inBounds, DIRS4, DIRS8 (languages/java/Utils.java).

import java.util.List;

class Solution {
    static List<String> parse(String data) {
        return Utils.lines(data);
    }

    // Helper methods
    static boolean fits(String barcode, int period) {
        for (int i = 0; i < period; i++) {
            char color = '?';

            for (int j = i; j < barcode.length(); j += period) {
                char c = barcode.charAt(j);
                if (c == '?') {
                    continue;
                }

                if (color != '?' && c != color) {
                    return false;
                }

                color = c;
            }
        }

        return true;
    }

    static int shortestPeriod(String barcode) {
        int period = 1;
        while (!fits(barcode, period)) {
            period++;
        }

        return period;
    }

    // Solutions
    static Object part1(List<String> data) {
        return data.stream().mapToInt(Solution::shortestPeriod).sum();
    }

    static Object part2(List<String> data) {
        return shortestPeriod(String.join("", data));
    }

    public static void main(String[] args) throws Exception {
        Utils.run(args, Solution::parse, Solution::part1, Solution::part2);
    }
}
