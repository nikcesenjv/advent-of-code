<?php
// Advent of Code 2026, day 2 - https://adventofcode.com/2026/day/2
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fwrite(STDERR, ...).

require __DIR__ . '/../../../languages/php/utils.php';

const ORDER = 'roygbv';

function parse(string $data): string
{
    return trim($data);
}

// Helper methods

// Solutions
function part1(string $data): int|string|null
{
    $position = 0;
    $total = 0;
    foreach (str_split($data) as $color) {
        $target = strpos(ORDER, $color);
        $total += ($target - $position + 5) % 6 + 1;
        $position = $target;
    }
    return $total;
}

function part2(string $data): int|string|null
{
    $best = 1;
    while ($best < 6 && !str_contains($data, ORDER[$best])) {
        $best++;
    }
    return 6 * strlen($data) - (6 - $best);
}

run('parse', 'part1', 'part2');
