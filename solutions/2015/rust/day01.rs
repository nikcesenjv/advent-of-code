// Advent of Code 2015, day 1 - https://adventofcode.com/2015/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with eprintln!.

#[path = "../../../languages/rust/utils.rs"]
mod utils; // lines, ints, counter, grid, paragraphs, in_bounds, run, DIRS4, DIRS8

type Data = Vec<String>;

fn parse(data: &str) -> Data {
    utils::lines(data)
}

// Helper methods

// Solutions
fn part1(data: &Data) -> Option<i64> {
    Some(data[0].chars().map(|c| if c == '(' { 1 } else { -1 }).sum())
}

fn part2(data: &Data) -> Option<i64> {
    let mut floor = 0;
    for (i, c) in data[0].chars().enumerate() {
        floor += if c == '(' { 1 } else { -1 };
        if floor < 0 {
            return Some(i as i64 + 1);
        }
    }
    None
}

fn main() {
    utils::run(parse, part1, part2);
}
