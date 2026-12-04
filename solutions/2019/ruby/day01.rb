# Advent of Code 2019, day 1 - https://adventofcode.com/2019/day/1
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with warn.

require_relative "../../../languages/ruby/utils"

def parse(data)
  ints(data)
end

# Helper methods
def calculate_fuel(num)
  num / 3 - 2
end

def calculate_fuel_total(num)
  calculated = calculate_fuel(num)
  return 0 if calculated <= 0

  calculated + calculate_fuel_total(calculated)
end

# Solutions
def part1(data)
  data.sum { |fuel| calculate_fuel(fuel) }
end

def part2(data)
  data.sum { |fuel| calculate_fuel_total(fuel) }
end

run(method(:parse), method(:part1), method(:part2))
