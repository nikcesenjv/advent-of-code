// Advent of Code 2026, day 5 - https://adventofcode.com/2026/day/5
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with eprintln!.

#[path = "../../../languages/rust/utils.rs"]
mod utils; // lines, ints, counter, grid, paragraphs, in_bounds, run, DIRS4, DIRS8

use std::collections::HashSet;

type Data = Vec<String>;

fn parse(data: &str) -> Data {
    let text = data.trim();
    text[1..text.len() - 1].split("] [").map(String::from).collect()
}

// Helper methods
fn number(text: &str) -> i64 {
    text.parse().unwrap_or(0)
}

fn press(value: i64, button: &str) -> i64 {
    if button == "oct" {
        return number(&format!("{value:o}"));
    }
    if button == "bksp" {
        return value / 10;
    }
    if let Some(rest) = button.strip_prefix('*') {
        return value * number(rest);
    }
    if let Some(rest) = button.strip_prefix('/') {
        return value / number(rest);
    }
    if let Some((old, new)) = button.split_once("->") {
        return number(&value.to_string().replace(old, new));
    }
    number(&format!("{value}{button}"))
}

fn reachable(buttons: &[String], mut presses: u64, limit: i64) -> HashSet<i64> {
    let mut seen: HashSet<i64> = HashSet::from([0]);
    let mut frontier: Vec<i64> = vec![0];

    while !frontier.is_empty() && presses > 0 {
        let pressed: HashSet<i64> = frontier
            .iter()
            .flat_map(|&value| buttons.iter().map(move |button| press(value, button)))
            .collect();
        frontier = pressed.into_iter().filter(|value| !seen.contains(value) && *value <= limit).collect();

        seen.extend(frontier.iter().copied());
        presses -= 1;
    }

    seen
}

// Solutions
fn part1(data: &Data) -> Option<i64> {
    Some(reachable(data, 3, i64::MAX).iter().sum())
}

fn part2(data: &Data) -> Option<i64> {
    Some(reachable(data, u64::MAX, 9999).iter().sum())
}

fn main() {
    utils::run(parse, part1, part2);
}
