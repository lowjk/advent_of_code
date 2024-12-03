#!/usr/bin/env python3

import datetime
import bisect
import aoc
from collections import Counter

solution_start = datetime.datetime.now()

left_list = []
right_list = []
for line in aoc.input(2024, 1):
    left_no, right_no = map(int, line.split())
    left_list.append(left_no)
    right_list.append(right_no)

left_list.sort()
right_list.sort()

distances = [abs(a - b) for a, b in zip(left_list, right_list)]
print("Part 1:", sum(distances))

left_count = Counter(left_list)
right_count = Counter(right_list)

similarity_score = 0
for num in (left_count.keys() & right_count.keys()):
    similarity_score += num * left_count[num] * right_count[num]

print("Part 2:", similarity_score)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
