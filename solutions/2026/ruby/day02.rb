# Advent of Code 2026, day 2 - https://adventofcode.com/2026/day/2
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with warn.

require_relative "../../../languages/ruby/utils"

ORDER = "roygbv"

def parse(data)
  data.strip
end

# Helper methods

# Solutions
def part1(data)
  "r#{data}".each_char.each_cons(2).sum { |a, b| (ORDER.index(b) - ORDER.index(a) - 1) % 6 + 1 }
end

def part2(data)
  best = (1...6).find { |i| data.include?(ORDER[i]) } || 6
  6 * data.length - (6 - best)
end

run(method(:parse), method(:part1), method(:part2))
