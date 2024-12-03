#!/usr/bin/env python3

import datetime
import aoc
import re

solution_start = datetime.datetime.now()

lines = aoc.input(2024, 3)

mul_en = True
do_mul = 0
dont_mul = 0
for line in lines:
    for m in re.finditer(r"mul\((\d+),(\d+)\)|do\(\)|don't\(\)", line):
        if m.group(0) == "do()":
            mul_en = True
        elif m.group(0) == "don't()":
            mul_en = False
        else:
            product = int(m.group(1)) * int(m.group(2))
            if mul_en:
                do_mul += product
            else:
                dont_mul += product

print("Part 1:", do_mul + dont_mul)
print("Part 2:", do_mul)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
