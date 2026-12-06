// Advent of Code 2015, day 1 - https://adventofcode.com/2015/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with System.err.
// Helpers: Utils.lines, ints, grid, paragraphs, inBounds, DIRS4, DIRS8 (languages/java/Utils.java).

import java.util.List;

class Solution {
    static List<String> parse(String data) {
        return Utils.lines(data);
    }

    // Helper methods

    // Solutions
    static Object part1(List<String> data) {
        int floor = 0;
        for (char c : data.get(0).toCharArray()) floor += c == '(' ? 1 : -1;
        return floor;
    }

    static Object part2(List<String> data) {
        int floor = 0;
        String line = data.get(0);
        for (int i = 0; i < line.length(); i++) {
            floor += line.charAt(i) == '(' ? 1 : -1;
            if (floor < 0) return i + 1;
        }
        return null;
    }

    public static void main(String[] args) throws Exception {
        Utils.run(args, Solution::parse, Solution::part1, Solution::part2);
    }
}
