<?php
// Advent of Code 2026, day 3 - https://adventofcode.com/2026/day/3
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fwrite(STDERR, ...).

require __DIR__ . '/../../../languages/php/utils.php';

function parse(string $data): array
{
    return lines($data);
}

// Helper methods
function is_tree(array $data, int $row, int $col): bool
{
    return $row >= 0 && $col >= 0 && ($data[$row][$col] ?? '') === '#';
}

// Solutions
function part1(array $data): int|string|null
{
    $total = 0;
    for ($top = 0; $top < count($data); $top++) {
        for ($bottom = $top + 1; $bottom < count($data); $bottom++) {
            $side = $bottom - $top;
            for ($col = 0; $col + $side < strlen($data[$top]); $col++) {
                if (is_tree($data, $top, $col) && is_tree($data, $top, $col + $side)
                    && is_tree($data, $bottom, $col) && is_tree($data, $bottom, $col + $side)) {
                    $total++;
                }
            }
        }
    }
    return $total;
}

function part2(array $data): int|string|null
{
    $trees = [];
    foreach ($data as $row => $line) {
        for ($col = 0; $col < strlen($line); $col++) {
            if ($line[$col] === '#') {
                $trees[] = [$row, $col];
            }
        }
    }

    $total = 0;
    foreach ($trees as $i => [$ar, $ac]) {
        foreach ($trees as $j => [$br, $bc]) {
            $down = $bc - $ac;
            $right = $ar - $br;
            if ($i !== $j && is_tree($data, $br + $down, $bc + $right) && is_tree($data, $ar + $down, $ac + $right)) {
                $total++;
            }
        }
    }
    return intdiv($total, 4);
}

run('parse', 'part1', 'part2');
