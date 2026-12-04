# Advent of Code 2026, day 3 - https://adventofcode.com/2026/day/3
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with warn.

require "set"
require_relative "../../../languages/ruby/utils"

def parse(data)
  lines(data).map { |row| row.tr("#.", "10").reverse.to_i(2) }
end

# Helper methods

# Solutions
def part1(data)
  data.each_with_index.sum do |upper, top|
    data.drop(top + 1).each.with_index(1).sum do |lower, side|
      both = upper & lower
      (both & (both >> side)).to_s(2).count("1")
    end
  end
end

def part2(data)
  trees = data.each_with_index.flat_map do |mask, row|
    (0...mask.bit_length).select { |col| mask[col] == 1 }.map { |col| Complex(col, row) }
  end
  known = trees.to_set

  total = trees.sum do |a|
    trees.count do |b|
      side = (b - a) * Complex::I
      a != b && known.include?(b + side) && known.include?(a + side)
    end
  end
  total / 4
end

run(method(:parse), method(:part1), method(:part2))
