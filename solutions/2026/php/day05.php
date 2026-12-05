<?php
// Advent of Code 2026, day 5 - https://adventofcode.com/2026/day/5
// Nik Česenj Vodovnik
// Input on stdin, part number as argument. Print only the answer; debug with fwrite(STDERR, ...).

require __DIR__ . '/../../../languages/php/utils.php'; // lines, ints, counter, grid, paragraphs, in_bounds, DIRS4, DIRS8

function parse(string $data): array
{
    return explode('] [', substr(trim($data), 1, -1));
}

// Helper methods
function press(int $value, string $button): int
{
    if ($button === 'oct') {
        return (int) decoct($value);
    }
    if ($button === 'bksp') {
        return intdiv($value, 10);
    }
    if ($button[0] === '*') {
        return $value * (int) substr($button, 1);
    }
    if ($button[0] === '/') {
        return intdiv($value, (int) substr($button, 1));
    }
    if (str_contains($button, '->')) {
        [$old, $new] = explode('->', $button, 2);
        $replaced = str_replace($old, $new, (string) $value);
        return $replaced === '' ? 0 : (int) $replaced;
    }

    return (int) ("$value$button");
}

function reachable(array $buttons, float $presses = INF, float $limit = INF): array
{
    $seen = [0 => true];
    $frontier = [0];

    while ($frontier && $presses > 0) {
        $next = [];
        foreach ($frontier as $value) {
            foreach ($buttons as $button) {
                $result = press($value, $button);
                if (!isset($seen[$result]) && $result <= $limit) {
                    $next[$result] = true;
                }
            }
        }
        $frontier = array_keys($next);
        foreach ($frontier as $value) {
            $seen[$value] = true;
        }
        $presses--;
    }

    return array_keys($seen);
}

// Solutions
function part1(array $data): int|string|null
{
    return array_sum(reachable($data, 3));
}

function part2(array $data): int|string|null
{
    return array_sum(reachable($data, INF, 9999));
}

run('parse', 'part1', 'part2');
