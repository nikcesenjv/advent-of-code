<?php
// Advent of Code 2015, day 1 - https://adventofcode.com/2015/day/1
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fwrite(STDERR, ...).

require __DIR__ . '/../../../languages/php/utils.php'; // lines, ints, counter, grid, paragraphs, in_bounds, DIRS4, DIRS8

function parse(string $data): array
{
    return lines($data);
}

// Helper methods

// Solutions
function part1(array $data): int|string|null
{
    $floor = 0;
    foreach (str_split($data[0]) as $char) {
        $floor += $char === '(' ? 1 : -1;
    }
    return $floor;
}

function part2(array $data): int|string|null
{
    $floor = 0;
    foreach (str_split($data[0]) as $position => $char) {
        $floor += $char === '(' ? 1 : -1;
        if ($floor < 0) {
            return $position + 1;
        }
    }
    return null;
}

run('parse', 'part1', 'part2');
