#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

equations = dict()
for line in aoc.input(2024, 7):
    (target, numbers) = line.split(": ")
    equations[int(target)] = list(map(int, numbers.split()))

def is_solvable(val, target, nums):
    # print(f"target: {target}, val: {val}, nums: {nums}")
    if val > target:
        return False
    if not len(nums):
        return val == target

    solvable = is_solvable(val + nums[0], target, nums[1:])
    if val > 0 and not solvable:
        solvable = is_solvable(val * nums[0], target, nums[1:])
    if val > 0 and not solvable:    # This works because the input does not contain any 0s, so the initial value will be omitted
        solvable = is_solvable(int(f"{val}{nums[0]}"), target, nums[1:])

    return solvable

total_calibration_result = sum([target for target, numbers in equations.items() if is_solvable(0, target, numbers)])
print("Part 1:", total_calibration_result)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
