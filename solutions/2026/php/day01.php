<?php
// Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fwrite(STDERR, ...).

require __DIR__ . '/../../../languages/php/utils.php';

function parse(string $data): array
{
    return counter($data);
}

// Helper methods
function top3_product(array $counts, bool $most_common): int
{
    uasort($counts, fn(int $a, int $b) => $most_common ? $b <=> $a : $a <=> $b);
    return array_product(array_slice(array_keys($counts), 0, 3));
}

// Solutions
function part1(array $data): int|string|null
{
    return top3_product($data, true);
}

function part2(array $data): int|string|null
{
    return top3_product($data, false);
}

run('parse', 'part1', 'part2');
