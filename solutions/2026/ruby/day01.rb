# Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with warn.

require_relative "../../../languages/ruby/utils"

def parse(data)
  counter(data)
end

# Helper methods
def top3_product(counts, most_common)
  sorted = counts.to_a.sort_by.with_index { |(_, count), i| [most_common ? -count : count, i] }
  sorted.first(3).map(&:first).reduce(1, :*)
end

# Solutions
def part1(data)
  top3_product(data, true)
end

def part2(data)
  top3_product(data, false)
end

run(method(:parse), method(:part1), method(:part2))
