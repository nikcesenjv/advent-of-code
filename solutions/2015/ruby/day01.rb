# Advent of Code 2015, day 1 - https://adventofcode.com/2015/day/1
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with warn.

require_relative "../../../languages/ruby/utils" # lines, ints, counter, grid, paragraphs, in_bounds?, DIRS4, DIRS8

def parse(data)
  lines(data)
end

# Helper methods

# Solutions
def part1(data)
  data[0].each_char.sum { |char| char == "(" ? 1 : -1 }
end

def part2(data)
  floor = 0
  data[0].each_char.with_index(1) do |char, position|
    floor += char == "(" ? 1 : -1
    return position if floor < 0
  end
  nil
end

run(method(:parse), method(:part1), method(:part2))
