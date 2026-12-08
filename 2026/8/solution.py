#!/usr/bin/env python3

import datetime
import aoc
import math


solution_start = datetime.datetime.now()


lines = aoc.input(2026, 8)
seed = next(lines).split(": ")[1]
start = int(next(lines).split(": ")[1])
length = int(next(lines).split(": ")[1])

def get_letter(i):
    """
    Determine the letter in the original seed for which the given index propagates from

    https://www.reddit.com/r/adventofcode/comments/1yfoqla/2026_day_8_solutions/19tsqed5ctudh/

    The algorithm appends onto the seed in a triangular pattern where the xth number to be added
    approximately follows n(n+1)/2, where n is the nth step. Rearranging this formula gives the
    quadratic formula (sqrt(8*x+1) - 1)/2.

    Each loop finds the end of the range of indices (n) from which the current index propagates
    from, and finds the exact source index by applying the offset from the triangular number
    recalculated from n. This repeats until the source index lies inside the original seed.
    """

    while i >= len(seed):
        x = i - len(seed)   # Index taking into account the initial seed length
        n = (math.isqrt(8*x + 1) - 1) // 2  # Determine the step on which this index is appended
        offset = x - (n * (n + 1) // 2) # Calculate the exact triangular number to find the offset
        i = 2 * n - offset  # Calculate source index
                            # 2 * n to account for original and appended letters
                            # -offset since the appended block is reversed and to add seed length
    return seed[i]

print(f"Part 1: {''.join(get_letter(i) for i in range(start-1,start-1+length))}")

start += 100000000000000

print(f"Part 2: {''.join(get_letter(i) for i in range(start-1,start-1+length))}")


solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
