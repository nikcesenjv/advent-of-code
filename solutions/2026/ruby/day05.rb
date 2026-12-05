# Advent of Code 2026, day 5 - https://adventofcode.com/2026/day/5
# Nik Česenj Vodovnik
# Input on stdin, part number as argument. Print only the answer; debug with warn.

require "set"
require_relative "../../../languages/ruby/utils" # lines, ints, counter, grid, paragraphs, in_bounds?, DIRS4, DIRS8

def parse(data)
  data.strip[1..-2].split("] [")
end

# Helper methods
def press(value, button)
  return value.to_s(8).to_i if button == "oct"
  return value / 10 if button == "bksp"
  return value * button[1..].to_i if button.start_with?("*")
  return value / button[1..].to_i if button.start_with?("/")

  if button.include?("->")
    old, new = button.split("->", 2)
    replaced = value.to_s.gsub(old, new)
    return replaced.empty? ? 0 : replaced.to_i
  end

  "#{value}#{button}".to_i
end

def reachable(buttons, presses = Float::INFINITY, limit = Float::INFINITY)
  seen = Set[0]
  frontier = Set[0]

  while !frontier.empty? && presses > 0
    pressed = Set.new(frontier.flat_map { |value| buttons.map { |button| press(value, button) } })
    frontier = pressed.select { |value| !seen.include?(value) && value <= limit }.to_set

    seen.merge(frontier)
    presses -= 1
  end

  seen
end

# Solutions
def part1(data)
  reachable(data, 3).sum
end

def part2(data)
  reachable(data, Float::INFINITY, 9999).sum
end

run(method(:parse), method(:part1), method(:part2))
