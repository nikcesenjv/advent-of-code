//! Small parsing helpers for puzzle inputs (Rust twin of languages/python/utils.py).
#![allow(dead_code)]

use std::fmt::Display;
use std::io::Read;

// (row, col) offsets
pub const DIRS4: [(i64, i64); 4] = [(-1, 0), (0, 1), (1, 0), (0, -1)]; // up, right, down, left
pub const DIRS8: [(i64, i64); 8] = [(-1, 0), (0, 1), (1, 0), (0, -1), (-1, 1), (1, 1), (1, -1), (-1, -1)];

fn normalize(data: &str) -> String {
    data.replace("\r\n", "\n").trim_matches('\n').to_string()
}

/// Non-trailing-blank lines of the input.
pub fn lines(data: &str) -> Vec<String> {
    normalize(data).split('\n').map(String::from).collect()
}

/// All (possibly negative) integers found in `text`.
pub fn ints(text: &str) -> Vec<i64> {
    let bytes = text.as_bytes();
    let mut result = Vec::new();
    let mut i = 0;
    while i < bytes.len() {
        let negative = bytes[i] == b'-' && bytes.get(i + 1).is_some_and(u8::is_ascii_digit);
        if !negative && !bytes[i].is_ascii_digit() {
            i += 1;
            continue;
        }
        let start = i;
        i += 1;
        while i < bytes.len() && bytes[i].is_ascii_digit() {
            i += 1;
        }
        result.push(text[start..i].parse().expect("integer out of range"));
    }
    result
}

/// How often each integer occurs in `text`, in order of first appearance.
pub fn counter(text: &str) -> Vec<(i64, usize)> {
    let mut counts: Vec<(i64, usize)> = Vec::new();
    let mut index = std::collections::HashMap::new();
    for n in ints(text) {
        let i = *index.entry(n).or_insert_with(|| {
            counts.push((n, 0));
            counts.len() - 1
        });
        counts[i].1 += 1;
    }
    counts
}

/// Input as a 2D vector of characters, indexed `g[row][col]`.
pub fn grid(data: &str) -> Vec<Vec<char>> {
    lines(data).iter().map(|line| line.chars().collect()).collect()
}

/// Blocks separated by blank lines.
pub fn paragraphs(data: &str) -> Vec<String> {
    normalize(data).split("\n\n").map(String::from).collect()
}

/// True if (row, col) lies inside the rectangular grid `g`.
pub fn in_bounds<T>(g: &[Vec<T>], row: i64, col: i64) -> bool {
    row >= 0 && (row as usize) < g.len() && col >= 0 && (col as usize) < g[0].len()
}

/// Read the input, parse it and print the requested part's answer (None = not implemented).
pub fn run<D, A: Display, B: Display>(
    parse: impl Fn(&str) -> D,
    part1: impl Fn(&D) -> Option<A>,
    part2: impl Fn(&D) -> Option<B>,
) {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).expect("cannot read stdin");
    let data = parse(&input);
    let answer = if std::env::args().nth(1).as_deref() == Some("2") {
        part2(&data).map(|a| a.to_string())
    } else {
        part1(&data).map(|a| a.to_string())
    };
    if let Some(answer) = answer {
        println!("{answer}");
    }
}
