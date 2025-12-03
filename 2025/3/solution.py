#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

banks = [list(line) for line in aoc.input(2025, 3)]

def max_joltage(batteries, remaining):
    if remaining == 1:
        yield max(batteries)
        return
    battery = max(batteries[:-(remaining-1)])
    i = batteries.index(battery)
    yield battery
    yield from max_joltage(batteries[i+1:], remaining - 1)

part_1 = 0
part_2 = 0
for bank in banks:
    part_1 += int("".join(battery for battery in max_joltage(bank, 2)))
    part_2 += int("".join(battery for battery in max_joltage(bank, 12)))

print("Part 1:", part_1)
print("Part 2:", part_2)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
