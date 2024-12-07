#!/usr/bin/env python3

import datetime
import aoc
import math

solution_start = datetime.datetime.now()

equations = dict()
for line in aoc.input(2024, 7):
    (target, numbers) = line.split(": ")
    equations[int(target)] = list(map(int, numbers.split()))

# Attempted to optimise the solution by skipping entire operations
# If only '+' was used and the target was exceeded, then using any kind of '*' and
# '||' operator would also always exceed the target
# Same goes if '+' or '*' only operations were used, then skip '||'
def is_solvable(val, target, nums, op=""):
    # print(f"target: {target}, val: {val}, nums: {nums}, ops: {op}")
    if val > target:
        return False, op, True
    if not len(nums):
        return val == target, op, False

    (solvable, ops, exceeded) = is_solvable(val + nums[0], target, nums[1:], '+')
    # print(ops)
    plus_exceeded = (exceeded and ops == '+' * len(ops))
    if val > 0 and not solvable and not (exceeded and ops == '+' * len(ops)):
        (solvable, ops, exceeded) = is_solvable(val * nums[0], target, nums[1:], '*')
        # print(ops)
    if val > 0 and not solvable and (not (exceeded and ops == '*' * len(ops)) or not plus_exceeded):    # This works because the input does not contain any 0s, so the initial value will be omitted
        (solvable, ops, exceeded) = is_solvable(int(f"{val}{nums[0]}"), target, nums[1:], '|')
        # print(ops)

    return solvable, op + ops, exceeded

solved = dict()
for target, numbers in equations.items():
    (solvable, ops, _) = is_solvable(0, target, numbers)
    if solvable:
        solved[target] = ops
print("Part 1:", sum([target for target, ops in solved.items() if '|' not in ops]))
print("Part 2:", sum([target for target, ops in solved.items()]))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
