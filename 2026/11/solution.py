#!/usr/bin/env python3

import datetime
import aoc
import sys
from collections import Counter


solution_start = datetime.datetime.now()


instructions = [line for line in aoc.input(2026, 11)]

def run(start, end):
    # Provide a range of numbers to initialise the software
    intervals = [[start, end, 1]]

    def split(intv, x):
        """Split intervals at a point indicating the start of the second interval"""
        a, b, cnt = intv
        # Possibility of returning an invalid interval, which will be checked in the merging phase
        return [[a, min(x-1, b), cnt], [max(x, a), b, cnt]]

    def add(intv, d):
        """Add d to all numbers in the interval"""
        a, b, cnt = intv
        return [a + d, b + d, cnt]

    def sub(intv, d):
        """Subtract all numbers in the interval from d"""
        a, b, cnt = intv
        return [d - b, d - a, cnt]

    for instruction in instructions:
        new_intervals = []

        # Parse instruction for each interval
        for interval in intervals:
            match instruction.split():
                case "acc", "=", "acc", "+", d, "if", "acc", "<", x:
                    intv1, intv2 = split(interval, int(x))
                    new_intervals.append(add(intv1, int(d)))
                    new_intervals.append(intv2)
                case "acc", "=", "acc", "+", d, "if", "acc", ">", x:
                    intv1, intv2 = split(interval, int(x) + 1)
                    new_intervals.append(intv1)
                    new_intervals.append(add(intv2, int(d)))
                case "acc", "=", d, "-", "acc", "if", "acc", "<", x:
                    intv1, intv2 = split(interval, int(x))
                    new_intervals.append(sub(intv1, int(d)))
                    new_intervals.append(intv2)
                case "acc", "=", d, "-", "acc", "if", "acc", ">", x:
                    intv1, intv2 = split(interval, int(x) + 1)
                    new_intervals.append(intv1)
                    new_intervals.append(sub(intv2, int(d)))
                case "acc", "=", "acc", "+", d:
                    new_intervals.append(add(interval, int(d)))
                case "acc", "=", d, "-", "acc":
                    new_intervals.append(sub(interval, int(d)))
                case _:
                    print(f"Could not parse instruction: \"{instruction}\"")
                    sys.exit(1)

        # Discard invalid intervals
        new_intervals = [intv for intv in new_intervals if intv[0] <= intv[1]]

        # Use a sweep-line algorithm to merge the intervals and their counts
        changes = Counter()

        for a, b, cnt in new_intervals:
            changes[a] += cnt
            changes[b+1] -= cnt

        intervals = []
        prev = None
        count = 0

        for pos in sorted(changes):
            if prev is not None and prev < pos and count != 0:
                a, b = prev, pos - 1

                # Join adjacent ranges having the same count
                if (intervals and
                    intervals[-1][1] + 1 == a and
                    intervals[-1][2] == count):
                    intervals[-1][1] = b
                else:
                    intervals.append([a, b, count])

            count += changes[pos]
            prev = pos

    return intervals

part_1 = run(2026, 2026)[0][0]
print(f"Part 1: {part_1}")

part_2 = [cnt for a, b, cnt in run(-float('inf'), float('inf')) if a <= 2026 <= b][0]
print(f"Part 2: {part_2}")


solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")