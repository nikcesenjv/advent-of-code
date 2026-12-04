// Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with System.err.
// Helpers: Utils.lines, ints, grid, paragraphs, inBounds, DIRS4, DIRS8 (languages/java/Utils.java).

import java.util.Comparator;
import java.util.Map;

class Solution {
    static Map<Long, Integer> parse(String data) {
        return Utils.counter(data);
    }

    // Helper function
    static long top3Product(Map<Long, Integer> counts, boolean mostCommon) {
        Comparator<Map.Entry<Long, Integer>> byCount = Map.Entry.comparingByValue();

        return counts.entrySet().stream()
                .sorted(mostCommon ? byCount.reversed() : byCount)
                .limit(3)
                .mapToLong(Map.Entry::getKey)
                .reduce(1, (a, b) -> a * b);
    }

    // Solutions
    static Object part1(Map<Long, Integer> data) {
        return top3Product(data, true);
    }

    static Object part2(Map<Long, Integer> data) {
        return top3Product(data, false);
    }

    public static void main(String[] args) throws Exception {
        Utils.run(args, Solution::parse, Solution::part1, Solution::part2);
    }
}
