#!/usr/bin/env python3

import datetime
import aoc
import functools

solution_start = datetime.datetime.now()

lines = aoc.input(2024, 19)

patterns = tuple(next(lines).split(", "))
next(lines)

@functools.cache
def valid_designs(design, patterns):
    if not design:
        return 1
    n = 0
    for pattern in patterns:
        i = len(pattern)
        n += pattern == design[:i] and valid_designs(design[i:], patterns)
    return n

possible = [valid_designs(design, patterns) for design in lines]
print("Part 1:", sum(1 for n in possible if n > 0))
print("Part 2:", sum(possible))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
