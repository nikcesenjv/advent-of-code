# Advent of Code 2026, day 4 - https://adventofcode.com/2026/day/4
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with warn.

require_relative "../../../languages/ruby/utils"

def parse(data)
  lines(data)
end

# Helper methods
def fits?(barcode, period)
  (0...period).all? do |start|
    colors = start.step(barcode.length - 1, period).map { |i| barcode[i] }.uniq
    (colors - ["?"]).size <= 1
  end
end

def shortest_period(barcode)
  (1..barcode.length).find { |period| fits?(barcode, period) }
end

# Solutions
def part1(data)
  data.sum { |barcode| shortest_period(barcode) }
end

def part2(data)
  shortest_period(data.join)
end

run(method(:parse), method(:part1), method(:part2))
