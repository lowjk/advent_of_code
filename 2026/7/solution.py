#!/usr/bin/env python3

import datetime
import aoc
import z3


solution_start = datetime.datetime.now()


s = z3.Solver()
for line in aoc.input(2026, 7):
    if "at" in line:
        loc, x, y = line.replace(" is at ", ',').split(',')
        x = int(x)
        y = int(y)
        s.add(z3.Real(f"{loc}_x") == x)
        s.add(z3.Real(f"{loc}_y") == y)
    elif "between" in line:
        loc, ref1, ref2 = line.replace(" is between ", " and ").split(" and ")
        s.add(2 * z3.Real(f"{loc}_x") == z3.Real(f"{ref1}_x") + z3.Real(f"{ref2}_x"))
        s.add(2 * z3.Real(f"{loc}_y") == z3.Real(f"{ref1}_y") + z3.Real(f"{ref2}_y"))
    else:
        loc, dx, dy, ref = line.replace(" is ", ',').replace(" from ", ',').split(',')
        dx = int(dx)
        dy = int(dy)
        s.add(z3.Real(f"{loc}_x") == z3.Real(f"{ref}_x") + dx)
        s.add(z3.Real(f"{loc}_y") == z3.Real(f"{ref}_y") + dy)

s.check()
m = s.model()

print(f"Part 1: {m[z3.Real("SHOVEL_x")]},{m[z3.Real("SHOVEL_y")]}")
print(f"Part 2: {m[z3.Real("X_x")]},{m[z3.Real("X_y")]}")


solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
