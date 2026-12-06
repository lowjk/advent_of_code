#!/usr/bin/env python3

import datetime
import aoc
from collections import defaultdict, deque
import numpy as np


solution_start = datetime.datetime.now()


graph = defaultdict(set)
for line in aoc.input(2026, 6):
    u, *vs = map(int, line.replace('-', ',').split(','))
    for v in vs:
        graph[u].add(v)
        graph[v].add(u)


# Part 1

# Assign coordinates to the grid using BFS
# Start from a random corner and its two neighbours
corner = [u for u, v in graph.items() if len(v) == 2][0]
neighbours = list(graph[corner])
grid = {corner: (0, 0),
        neighbours[0]: (0, 1),
        neighbours[1]: (1, 0)}

seen = {corner, *neighbours}
q = deque((graph[neighbours[0]] | graph[neighbours[1]]) - seen)
while q:
    u = q.popleft()
    if u in seen:
        continue
    seen.add(u)

    # Check for neighbouring IDs that have been assigned coordinates
    seen_v = graph[u] & seen
    if len(seen_v) == 1:
        # Only one neighbour, point lies on top or left side of grid
        v = next(iter(seen_v))
        c = grid[v]
        if c[0] == 0:
            grid[u] = (0, c[1] + 1)
        elif c[1] == 0:
            grid[u] = (c[0] + 1, 0)
        else:
            raise ValueError("Expected top or left neighbour, but coordinates are non-zero")
    elif len(seen_v) == 2:
        # Two neighbours, point lies diagonally
        v1, v2 = list(seen_v)
        c1, c2 = grid[v1], grid[v2]
        grid[u] = (max(c1[0], c2[0]), max(c1[1], c2[1]))
    else:
        raise ValueError("Too many neighbours")

    for nxt in (graph[u] - seen):
        q.append(nxt)

n = next(reversed(grid.values()))[0]
midpoint = (n // 2, n // 2)
midpoint_id = next(k for k, v in grid.items() if v == midpoint)

print(f"Part 1: {midpoint_id}")


# Part 2

# Use Barycentric coordinates to avoid matrix inversion
# Find weights w_1, w_2, w_3 (where w_1 + w_2 + w_3 = 1) such that:
#   x_2026 = w_1 * x_1 + w_2 * x_2 + w_3 * x_3
#   y_2026 = w_1 * y_1 + w_2 * y_2 + w_3 * y_3
# Apply those exact same weights to the transformed points
#   u_2026 = w_1 * u_1 + w_2 * u_2 + w_3 * u_3
#   v_2026 = w_1 * v_1 + w_2 * v_2 + w_3 * v_3
x1, y1 = grid[1]
x2, y2 = grid[2]
x3, y3 = grid[3]
x2026, y2026 = grid[2026]

a = np.array([[x1, x2, x3], [y1, y2, y3], [1, 1, 1]])
b = np.array([x2026, y2026, 1])
w = np.linalg.solve(a, b)

x = int(np.dot(w, np.array([47, 29, 56])))
y = int(np.dot(w, np.array([30, 59, 35])))

print(f"Part 2: {x},{y}")


solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
