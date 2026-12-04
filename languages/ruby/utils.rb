# Small parsing helpers for puzzle inputs (Ruby twin of languages/python/utils.py).

# [row, col] offsets
DIRS4 = [[-1, 0], [0, 1], [1, 0], [0, -1]].freeze # up, right, down, left
DIRS8 = (DIRS4 + [[-1, 1], [1, 1], [1, -1], [-1, -1]]).freeze

def normalize(data)
  data.gsub("\r\n", "\n").gsub(/\A\n+|\n+\z/, "")
end

# Non-trailing-blank lines of the input.
def lines(data)
  normalize(data).split("\n", -1)
end

# All (possibly negative) integers found in text.
def ints(text)
  text.scan(/-?\d+/).map(&:to_i)
end

# How often each integer occurs in text, in order of first appearance.
def counter(text)
  ints(text).tally
end

# Input as a 2D array of characters, indexed g[row][col].
def grid(data)
  lines(data).map(&:chars)
end

# Blocks separated by blank lines.
def paragraphs(data)
  normalize(data).split("\n\n")
end

# True if (row, col) lies inside the rectangular grid g.
def in_bounds?(g, row, col)
  row >= 0 && row < g.length && col >= 0 && col < g[0].length
end

# Read the input, parse it and print the requested part's answer (nil = not implemented).
def run(parse, part1, part2)
  data = parse.call($stdin.read)
  answer = (ARGV[0] == "2" ? part2 : part1).call(data)
  puts answer unless answer.nil?
end
