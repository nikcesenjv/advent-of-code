// Advent of Code 2026, day 2 - https://adventofcode.com/2026/day/2
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with eprintln!.

#[path = "../../../languages/rust/utils.rs"]
mod utils;

const ORDER: &str = "roygbv";

type Data = String;

fn parse(data: &str) -> Data {
    data.trim().to_string()
}

// Helper methods

// Solutions
fn part1(data: &Data) -> Option<i64> {
    let mut position = 0;
    let mut total = 0;
    for color in data.chars() {
        let target = ORDER.find(color)? as i64;
        total += (target - position + 5) % 6 + 1;
        position = target;
    }
    Some(total)
}

fn part2(data: &Data) -> Option<i64> {
    let best = ORDER.chars().skip(1).position(|color| data.contains(color)).map_or(6, |i| i as i64 + 1);
    Some(6 * data.len() as i64 - (6 - best))
}

fn main() {
    utils::run(parse, part1, part2);
}
