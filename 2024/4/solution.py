#!/usr/bin/env python3

import datetime
import aoc
import numpy as np
import re

solution_start = datetime.datetime.now()

grid = np.array([[c for c in line] for line in aoc.input(2024, 4)])

def rows_cols_and_diags(grid):
    for row in grid:
        yield ''.join(row)
    
    for col in grid.T:
        yield ''.join(col)

    for i in range(-grid.shape[0] + 1, grid.shape[1]):
        yield ''.join(grid[::-1, :].diagonal(i))

    for i in range(grid.shape[1] - 1, -grid.shape[0], -1):
        yield ''.join(grid.diagonal(i))

xmas_count = 0
for line in rows_cols_and_diags(grid):
    xmas_count += len(re.findall(r"(?=(XMAS|SAMX))", line))

print("Part 1:", xmas_count)

x_mas_count = 0
for i in range(1, len(grid) - 1):
    for j in range(1, len(grid[0]) - 1):
        if grid[i][j] == 'A':
            corners = [grid[i-1][j-1], grid[i-1][j+1], grid[i+1][j-1], grid[i+1][j+1]]
            if corners.count('M') == 2 and corners.count('S') == 2 and corners[0] != corners[3]:
                x_mas_count += 1

print("Part 2:", x_mas_count)
    
solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
