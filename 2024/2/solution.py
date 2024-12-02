#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

reports = [list(map(int, line.split())) for line in aoc.input(2024, 2)]

def is_safe(report):
    if report != sorted(report) and report != sorted(report, reverse=True):
        return False

    for i in range(len(report) - 1):
        difference = abs(report[i] - report[i + 1])
        if difference < 1 or difference > 3:
            return False

    return True

safe_report_count = list(map(is_safe, reports)).count(True)
print("Part 1:", safe_report_count)

def is_safe_with_tolerance(report):
    if is_safe(report):
        return True

    # Remove one level from report and test safety again
    for i in range(len(report)):
        new_report = [report[j] for j in range(len(report)) if j != i]
        if is_safe(new_report):
            return True

    return False

safe_report_count = list(map(is_safe_with_tolerance, reports)).count(True)
print("Part 2:", safe_report_count)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
