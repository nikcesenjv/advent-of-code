// Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with eprintln!.

#[path = "../../../languages/rust/utils.rs"]
mod utils;

type Data = Vec<(i64, usize)>; // (id, how often it occurs), in order of first appearance

fn parse(data: &str) -> Data {
    utils::counter(data)
}

// Helper methods
fn top3_product(counts: &Data, most_common: bool) -> i64 {
    let mut sorted = counts.clone();
    sorted.sort_by(|a, b| if most_common { b.1.cmp(&a.1) } else { a.1.cmp(&b.1) });
    sorted.iter().take(3).map(|&(id, _)| id).product()
}

// Solutions
fn part1(data: &Data) -> Option<i64> {
    Some(top3_product(data, true))
}

fn part2(data: &Data) -> Option<i64> {
    Some(top3_product(data, false))
}

fn main() {
    utils::run(parse, part1, part2);
}
