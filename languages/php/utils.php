<?php
// Small parsing helpers for puzzle inputs (PHP twin of languages/python/utils.py).

// [row, col] offsets
const DIRS4 = [[-1, 0], [0, 1], [1, 0], [0, -1]]; // up, right, down, left
const DIRS8 = [[-1, 0], [0, 1], [1, 0], [0, -1], [-1, 1], [1, 1], [1, -1], [-1, -1]];

function normalize(string $data): string
{
    return trim(str_replace("\r\n", "\n", $data), "\n");
}

/** Non-trailing-blank lines of the input. */
function lines(string $data): array
{
    return explode("\n", normalize($data));
}

/** All (possibly negative) integers found in $text. */
function ints(string $text): array
{
    preg_match_all('/-?\d+/', $text, $matches);

    return array_map('intval', $matches[0]);
}

/** How often each integer occurs in $text, in order of first appearance. */
function counter(string $text): array
{
    return array_count_values(ints($text));
}

/** Input as a 2D array of characters, indexed $g[row][col]. */
function grid(string $data): array
{
    return array_map('str_split', lines($data));
}

/** Blocks separated by blank lines. */
function paragraphs(string $data): array
{
    return explode("\n\n", normalize($data));
}

/** True if (row, col) lies inside the rectangular grid $g. */
function in_bounds(array $g, int $row, int $col): bool
{
    return $row >= 0 && $row < count($g) && $col >= 0 && $col < count($g[0]);
}

/** Read the input, parse it and print the requested part's answer (null = not implemented). */
function run(callable $parse, callable $part1, callable $part2): void
{
    global $argv;
    $data = $parse(stream_get_contents(STDIN));
    $answer = (($argv[1] ?? '1') === '2' ? $part2 : $part1)($data);
    if ($answer !== null) {
        echo $answer, "\n";
    }
}
