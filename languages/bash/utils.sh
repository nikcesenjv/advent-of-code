# Small parsing helpers for puzzle inputs (Bash twin of languages/python/utils.py).
# The helpers read from stdin and write one item per line.

# Non-trailing-blank lines of the input.
lines() {
  awk '{ sub(/\r$/, "") }
       length { while (blank) { print ""; blank-- }; print; seen = 1; next }
       seen { blank++ }'
}

# All (possibly negative) integers in the input.
ints() {
  grep -oE -- '-?[0-9]+' || true
}

# "<integer> <how often it occurs>", in order of first appearance.
counter() {
  ints | awk '!count[$0]++ { order[++n] = $0 }
              END { for (i = 1; i <= n; i++) print order[i], count[order[i]] }'
}

# Reads the input, parses it and runs the requested part, which prints its answer.
run() {
  local data
  data=$(parse)
  "part${1:-1}" <<<"$data"
}
