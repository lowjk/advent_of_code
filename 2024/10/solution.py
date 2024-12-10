#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

grid = [[int(c) for c in line] for line in aoc.input(2024, 10)]
m = len(grid)
n = len(grid[0])

def move(p, d):
    return (p[0] + d[0], p[1] + d[1])

def tile(p):
    return grid[p[0]][p[1]]

def out_of_bounds(p):
    return p[0] < 0 or p[0] >= m or p[1] < 0 or p[1] >= m

trailheads = []
for i in range(m):
    for j in range(n):
        if grid[i][j] == 0:
            trailheads.append((i, j))

def dfs(pos, visited=None, distinct=False):
    if not distinct:
        if visited is None:
            visited = set()
        if pos in visited:
            return 0
        else:
            visited.add(pos)
    
    h = tile(pos)
    if h == 9:
        return 1

    score = 0
    for dir in ((0, -1), (-1, 0), (0, 1), (1, 0)):
        pos_nxt = move(pos, dir)
        if out_of_bounds(pos_nxt) or tile(pos_nxt) != h + 1:
            continue
        score += dfs(pos_nxt, visited, distinct)

    return score

print("Part 1:", sum([dfs(start) for start in trailheads]))
print("Part 1:", sum([dfs(start, distinct=True) for start in trailheads]))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
