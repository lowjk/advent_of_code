#!/usr/bin/env python3

import datetime
import aoc
import functools

solution_start = datetime.datetime.now()

lines = iter(aoc.input(2024, 5))
rules = dict()
while (line := next(lines)) is not None and line:
    (page_1, page_2) = map(int, line.split('|'))
    rules[(page_1, page_2)] = -1
    rules[(page_2, page_1)] = 1

updates = list([list(map(int, line.split(','))) for line in lines])

part_1 = 0
part_2 = 0
for update in updates:
    sorted_update = sorted(update, key=functools.cmp_to_key(lambda a, b: rules.get((a, b), 0)))
    if update == sorted_update:
        part_1 += update[int((len(update) - 1) / 2)]
    else:
        part_2 += sorted_update[int((len(update) - 1) / 2)]

print("Part 1:", part_1)
print("Part 2:", part_2)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
