// Advent of Code 2026, day 2 - https://adventofcode.com/2026/day/2
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with System.err.

class Solution {
    static final String ORDER = "roygbv";

    static String parse(String data) {
        return data.strip();
    }

    // Helper methods

    // Solutions
    static Object part1(String data) {
        int position = 0;
        int total = 0;
        for (char color : data.toCharArray()) {
            int target = ORDER.indexOf(color);
            total += (target - position + 5) % 6 + 1;
            position = target;
        }

        return total;
    }

    static Object part2(String data) {
        int best = 1;
        while (best < 6 && data.indexOf(ORDER.charAt(best)) < 0) {
            best++;
        }

        return 6 * data.length() - (6 - best);
    }

    public static void main(String[] args) throws Exception {
        Utils.run(args, Solution::parse, Solution::part1, Solution::part2);
    }
}
