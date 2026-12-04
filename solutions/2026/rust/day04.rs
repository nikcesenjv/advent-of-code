// Advent of Code 2026, day 4 - https://adventofcode.com/2026/day/4
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with eprintln!.

#[path = "../../../languages/rust/utils.rs"]
mod utils;

type Data = Vec<String>;

fn parse(data: &str) -> Data {
    utils::lines(data)
}

// Helper methods
fn fits(barcode: &[u8], period: usize) -> bool {
    for start in 0..period {
        let mut color = b'?';
        for &c in barcode.iter().skip(start).step_by(period) {
            if c == b'?' {
                continue;
            }
            if color != b'?' && c != color {
                return false;
            }
            color = c;
        }
    }
    true
}

fn shortest_period(barcode: &str) -> i64 {
    let mut period = 1;
    while !fits(barcode.as_bytes(), period) {
        period += 1;
    }
    period as i64
}

// Solutions
fn part1(data: &Data) -> Option<i64> {
    Some(data.iter().map(|barcode| shortest_period(barcode)).sum())
}

fn part2(data: &Data) -> Option<i64> {
    Some(shortest_period(&data.concat()))
}

fn main() {
    utils::run(parse, part1, part2);
}
