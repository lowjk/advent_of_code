#!/usr/bin/env python3

import datetime
import aoc
import functools

solution_start = datetime.datetime.now()

stones = list(map(int, next(aoc.input(2024, 11)).split()))

# Returns the number of stones that a stone produces after a certain number of blinks
@functools.cache
def blink(stone, blinks):
    if blinks == 0:
        return 1
    if stone == 0:
        return blink(1, blinks - 1)
    s = str(stone)
    if len(s) % 2 == 0:
        m = len(s) // 2
        return blink(int(s[:len(s)//2]), blinks - 1) + blink(int(s[len(s)//2:]), blinks - 1)
    return blink(stone * 2024, blinks - 1)

print("Part 1:", sum([blink(stone, 25) for stone in stones]))
print("Part 2:", sum([blink(stone, 75) for stone in stones]))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
