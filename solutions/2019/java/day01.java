// Advent of Code 2019, day 1 - https://adventofcode.com/2019/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with System.err.
// Helpers: Utils.lines, ints, grid, paragraphs, inBounds, DIRS4, DIRS8 (languages/java/Utils.java).

import java.util.List;

class Solution {
    static List<Long> parse(String data) {
        return Utils.ints(data);
    }

    // Helpers
    static long calculateFuel(long num) {
        return Math.floorDiv(num, 3) - 2;
    }

    static long calculateFuelTotal(long num) {
        long calculated = calculateFuel(num);
        if (calculated <= 0) {
            return 0;
        }

        return calculated + calculateFuelTotal(calculated);
    }

    // Solutions
    static Object part1(List<Long> data) {
        return data.stream().mapToLong(Solution::calculateFuel).sum();
    }

    static Object part2(List<Long> data) {
        return data.stream().mapToLong(Solution::calculateFuelTotal).sum();
    }

    public static void main(String[] args) throws Exception {
        Utils.run(args, Solution::parse, Solution::part1, Solution::part2);
    }
}
