#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

ranges = next(aoc.input(2025, 2)).split(',')
ranges = [list(map(int, num_range.split('-'))) for num_range in ranges]

part_1 = []
part_2 = []

# https://stackoverflow.com/a/29489919/21363986
# This can be used to find the shortest repeating subsequence
for start, end in ranges:
    for num in range(start, end + 1):
        s = str(num)
        i = (s+s).find(s, 1, -1)    # Finds ending index of shortest subsequence
        if i == -1:
            continue
        if (len(s) // i) % 2 == 0:
            part_1.append(num)
            part_2.append(num)
        else:
            part_2.append(num)

print("Part 1:", sum(part_1))
print("Part 2:", sum(part_2))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
