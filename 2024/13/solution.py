#!/usr/bin/env python3

import datetime
import aoc
import re

solution_start = datetime.datetime.now()

lines = tuple(aoc.input(2024, 13))

def integer_linalg_solver(a, b):
    (x1, y1), (x2, y2) = a
    (t1, t2) = b
    y = (x1 * t2 - x2 * t1) / (x1 * y2 - x2 * y1)
    x = (t1 - y1 * y) / x1
    if x == int(x) and y == int(y):
        return int(x), int(y)
    else:
        return None

part_1 = 0
part_2 = 0

for i in range(0, len(lines), 4):
    m = re.search(r"^Button A: X\+(\d+), Y\+(\d+)$", lines[i])
    a_x, a_y = int(m.group(1)), int(m.group(2))
    m = re.search(r"^Button B: X\+(\d+), Y\+(\d+)$", lines[i + 1])
    b_x, b_y = int(m.group(1)), int(m.group(2))
    m = re.search(r"^Prize: X=(\d+), Y=(\d+)$", lines[i + 2])
    t_x, t_y = int(m.group(1)), int(m.group(2))
    # Part 1
    result = integer_linalg_solver([[a_x, b_x], [a_y, b_y]], [t_x, t_y])
    if result is not None:
        a, b = result
        if 0 <= a < 100 and 0 <= b < 100:
            part_1 += a * 3 + b
    # Part 2
    result = integer_linalg_solver([[a_x, b_x], [a_y, b_y]], [t_x + 10000000000000, t_y + 10000000000000])
    if result is not None:
        a, b = result
        if a >= 0 and b >= 0:
            part_2 += a * 3 + b

print("Part 1:", part_1)
print("Part 2:", part_2)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
