<?php
// Advent of Code 2026, day 4 - https://adventofcode.com/2026/day/4
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fwrite(STDERR, ...).

require __DIR__ . '/../../../languages/php/utils.php';

function parse(string $data): array
{
    return lines($data);
}

// Helper methods
function fits(string $barcode, int $period): bool
{
    for ($start = 0; $start < $period; $start++) {
        $color = '?';
        for ($i = $start; $i < strlen($barcode); $i += $period) {
            $c = $barcode[$i];
            if ($c === '?') {
                continue;
            }
            if ($color !== '?' && $c !== $color) {
                return false;
            }
            $color = $c;
        }
    }
    return true;
}

function shortest_period(string $barcode): int
{
    $period = 1;
    while (!fits($barcode, $period)) {
        $period++;
    }
    return $period;
}

// Solutions
function part1(array $data): int|string|null
{
    return array_sum(array_map('shortest_period', $data));
}

function part2(array $data): int|string|null
{
    return shortest_period(implode('', $data));
}

run('parse', 'part1', 'part2');
