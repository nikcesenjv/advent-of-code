// Advent of Code 2026, day 3 - https://adventofcode.com/2026/day/3
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with eprintln!.

#[path = "../../../languages/rust/utils.rs"]
mod utils;

type Data = Vec<String>;

fn parse(data: &str) -> Data {
    utils::lines(data)
}

// Helper methods
fn is_tree(data: &Data, row: i64, col: i64) -> bool {
    row >= 0 && col >= 0 && data.get(row as usize).and_then(|line| line.as_bytes().get(col as usize)) == Some(&b'#')
}

// Solutions
fn part1(data: &Data) -> Option<i64> {
    let rows = data.len() as i64;
    let width = data[0].len() as i64;
    let mut total = 0;
    for top in 0..rows {
        for bottom in top + 1..rows {
            let side = bottom - top;
            for col in 0..width - side {
                if is_tree(data, top, col) && is_tree(data, top, col + side)
                    && is_tree(data, bottom, col) && is_tree(data, bottom, col + side)
                {
                    total += 1;
                }
            }
        }
    }
    Some(total)
}

fn part2(data: &Data) -> Option<i64> {
    let mut trees = Vec::new();
    for (row, line) in data.iter().enumerate() {
        for (col, cell) in line.bytes().enumerate() {
            if cell == b'#' {
                trees.push((row as i64, col as i64));
            }
        }
    }

    let mut total = 0;
    for &(ar, ac) in &trees {
        for &(br, bc) in &trees {
            let (down, right) = (bc - ac, ar - br);
            if (ar, ac) != (br, bc) && is_tree(data, br + down, bc + right) && is_tree(data, ar + down, ac + right) {
                total += 1;
            }
        }
    }
    Some(total / 4)
}

fn main() {
    utils::run(parse, part1, part2);
}
