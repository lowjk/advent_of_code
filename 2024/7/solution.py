#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

equations = dict()
for line in aoc.input(2024, 7):
    (target, numbers) = line.split(": ")
    equations[int(target)] = list(map(int, numbers.split()))

def is_solvable(val, target, nums, ops=""):
    # print(f"target: {target}, val: {val}, nums: {nums}")
    if val > target:
        return False, ops
    if not len(nums):
        return val == target, ops

    (solvable, new_ops) = is_solvable(val + nums[0], target, nums[1:], ops + '+')
    if val > 0 and not solvable:
        (solvable, new_ops) = is_solvable(val * nums[0], target, nums[1:], ops + '*')
    if val > 0 and not solvable:    # This works because the input does not contain any 0s, so the initial value will be omitted
        (solvable, new_ops) = is_solvable(int(f"{val}{nums[0]}"), target, nums[1:], ops + '|')

    return solvable, new_ops

solved = dict()
for target, numbers in equations.items():
    (solvable, ops) = is_solvable(0, target, numbers)
    if solvable:
        solved[target] = ops
print("Part 1:", sum([target for target, ops in solved.items() if '|' not in ops]))
print("Part 2:", sum([target for target, ops in solved.items()]))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
