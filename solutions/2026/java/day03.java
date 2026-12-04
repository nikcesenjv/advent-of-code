// Advent of Code 2026, day 3 - https://adventofcode.com/2026/day/3
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with System.err.

import java.util.ArrayList;
import java.util.List;

class Solution {
    static List<String> parse(String data) {
        return Utils.lines(data);
    }

    // Helper methods
    static boolean isTree(List<String> data, int row, int col) {
        return row >= 0 && row < data.size() && col >= 0 && col < data.get(row).length()
                && data.get(row).charAt(col) == '#';
    }

    // Solutions
    static Object part1(List<String> data) {
        int total = 0;
        for (int top = 0; top < data.size(); top++) {
            for (int bottom = top + 1; bottom < data.size(); bottom++) {
                int side = bottom - top;
                for (int col = 0; col + side < data.get(top).length(); col++) {
                    if (isTree(data, top, col) && isTree(data, top, col + side)
                            && isTree(data, bottom, col) && isTree(data, bottom, col + side)) {
                        total++;
                    }
                }
            }
        }

        return total;
    }

    static Object part2(List<String> data) {
        List<int[]> trees = new ArrayList<>();
        for (int row = 0; row < data.size(); row++) {
            for (int col = 0; col < data.get(row).length(); col++) {
                if (isTree(data, row, col)) {
                    trees.add(new int[] {row, col});
                }
            }
        }

        int total = 0;
        for (int[] a : trees) {
            for (int[] b : trees) {
                int down = b[1] - a[1];
                int right = a[0] - b[0];
                if (a != b && isTree(data, b[0] + down, b[1] + right) && isTree(data, a[0] + down, a[1] + right)) {
                    total++;
                }
            }
        }

        return total / 4;
    }

    public static void main(String[] args) throws Exception {
        Utils.run(args, Solution::parse, Solution::part1, Solution::part2);
    }
}
