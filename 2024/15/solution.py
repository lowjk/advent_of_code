#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

aoc.input(2024, 15)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
