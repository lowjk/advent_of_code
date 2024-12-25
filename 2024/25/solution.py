#!/usr/bin/env python3

import datetime
import aoc
import itertools
import numpy as np

solution_start = datetime.datetime.now()

keys = list()
locks = list()
heights = np.array([-1, -1, -1, -1, -1])
lock_or_key = 0 # Negative for lock, positive for key, zero for unknown
for line in aoc.input(2024, 25):
    if not line:
        locks.append(heights) if lock_or_key < 0 else keys.append(heights)
        heights = np.array([-1, -1, -1, -1, -1])
        lock_or_key = 0
        continue
    if not lock_or_key:
        if line == "#####":
            lock_or_key = -1
        else:
            lock_or_key = 1
    for i, c in enumerate(line):
        if c == '#':
            heights[i] += 1

locks.append(heights) if lock_or_key < 0 else keys.append(heights)

fit = 0
for lock, key in itertools.product(locks, keys):
    if any(height > 5 for height in (lock + key)):
        continue
    fit += 1

print("Part 1:", fit)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
