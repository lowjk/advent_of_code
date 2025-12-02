#!/usr/bin/env python3

import datetime
import aoc


solution_start = datetime.datetime.now()

rotations = []
for line in aoc.input(2025, 1):
    direction = -1 if line[0] == 'L' else 1
    distance = int(line[1:])
    rotations.append(direction * distance)

# Starting point for dial
dial = 50

part_1 = 0
part_2 = 0
for rot in rotations:
    modified_dial = dial + rot

    # Find minimum and maximum value of dial, exclude starting position
    if rot < 0:
        min_dial = modified_dial
        max_dial = dial - 1
    else:
        min_dial = dial + 1
        max_dial = modified_dial
    # Find all values divisible by 100 between the min and max dial value (inclusive)
    lo_mod = min_dial % 100
    if lo_mod != 0:
        min_dial += (100 - lo_mod)
    max_dial -= max_dial % 100
    if min_dial <= max_dial:
        part_2 += ((max_dial - min_dial) // 100) + 1
        
    dial = modified_dial % 100
    part_1 += (dial == 0)

print("Part 1:", part_1)
print("Part 2:", part_2)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
