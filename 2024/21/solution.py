#!/usr/bin/env python3

# https://www.reddit.com/r/adventofcode/comments/1hj2odw/2024_day_21_solutions/m34rqwh/
# https://github.com/mkern75/AdventOfCodePython/blob/main/year2024/Day21.py

import datetime
import aoc
import functools

solution_start = datetime.datetime.now()

codes = tuple(aoc.input(2024, 21))

numpad = {'7': (0, 0), '8': (0, 1), '9': (0, 2),
          '4': (1, 0), '5': (1, 1), '6': (1, 2),
          '1': (2, 0), '2': (2, 1), '3': (2, 2),
                       '0': (3, 1), 'A': (3, 2)}

dirpad = {             '^': (0, 1), 'A': (0, 2),
          '<': (1, 0), 'v': (1, 1), '>': (1, 2)}

@functools.cache
def find_direct_paths(start, end):
    pad = numpad if start in numpad and end in numpad else dirpad
    d = tuple(b - a for a, b in zip(pad[start], pad[end]))
    vert = '^' * -d[0] if d[0] < 0 else 'v' * d[0]
    hori = '<' * -d[1] if d[1] < 0 else '>' * d[1]
    if start in "741<" and end in "0^A":
        return {hori + vert}
    elif start in "0^A" and end in "741<":
        return {vert + hori}
    else:
        return {vert + hori, hori + vert}

# Break a sequence up into segments and find the direct paths for each segment
# e.g. 02A -> [A0, 02, 2A] -> [(<A), (>^A, ^>A), (vA)]
# From there on, given each possible path for a segment, find the minimum length for that segment
@functools.cache
def shortest_sequence_length(seq, depth):
    if depth <= 0:
        return len(seq)
    min_length = 0
    for start, end in zip('A' + seq[:-1], seq):
        min_length += min(shortest_sequence_length(path + 'A', depth - 1) for path in find_direct_paths(start, end))
    return min_length

# The number of iterations is the number of transitions from numpad to dirpad and from dirpad to dirpad
print("Part 1:", sum(int(code[:-1]) * shortest_sequence_length(code, 1 + 2) for code in codes))
print("Part 2:", sum(int(code[:-1]) * shortest_sequence_length(code, 1 + 25) for code in codes))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
