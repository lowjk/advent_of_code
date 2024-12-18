#!/usr/bin/env python3

import datetime
import aoc
import heapq
import functools
import time

solution_start = datetime.datetime.now()

# Modify if using example input
grid_size = 70
n_bytes = 1024

bytes = tuple(tuple(map(int, line.split(','))) for line in aoc.input(2024, 18))

start = (0, 0)
end = (grid_size, grid_size)

@functools.cache
def corrupted_bytes(n):
    return frozenset(bytes[i] for i in range(n))

@functools.cache
def out_of_bounds(p):
    return any(x < 0 or x > grid_size for x in p)

def print_image(corrupted, path, visited, to_explore):
    print("\x1b[H", end="")     # Move cursor to home position
    for i in range(grid_size + 1):
        row = ""
        for j in range(grid_size + 1):
            p = (i, j)
            if p in path:
                row += "\x1b[31mO\x1b[0m"
            elif p in visited:
                row += "\x1b[32mO\x1b[0m"
            elif p in corrupted:
                row += '#'
            elif p in to_explore:
                row += 'O'
            else:
                row += '.'
        print(row)
    time.sleep(10 / grid_size ** 2)

# A* algorithm using the heuristic steps + distance to end
@functools.cache
def astar(corrupted, visualise=False):
    if visualise: print("\x1bc", end="")    # Clear screen
    visited = set()
    to_explore = set()
    steps = 0
    path = set()
    queue = [(2 * grid_size, steps, start, path)]
    while queue:
        (_, steps, p, path) = heapq.heappop(queue)
        if p in visited:
            continue
        visited.add(p)
        if visualise:
            print_image(corrupted, path, visited, to_explore)
        if p == end:
            return steps
        for d in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            p_next = (p[0] + d[0], p[1] + d[1])
            if out_of_bounds(p_next) or p_next in corrupted or p_next in visited:
                continue
            distance_to_end = 2 * grid_size - (p_next[0] + p_next[1])
            heapq.heappush(queue, (steps + 1 + distance_to_end, steps + 1, p_next, path | {p_next}))
            to_explore.add(p_next)

    return None
print("Part 1:", astar(corrupted_bytes(n_bytes), True))

# Use shooting method for part 2
a = n_bytes
b = len(bytes)
m = (a + b) // 2

# Find the boundary where adding an additonal byte prevents any solution from being found
while a < m:
    corrupted = corrupted_bytes(m)
    extra_corrupted = corrupted_bytes(m + 1)
    # Solution found for both sets
    if astar(corrupted) and astar(extra_corrupted):
        a = m
    # No solution found
    elif not astar(corrupted) and not astar(extra_corrupted):
        b = m
    # Solution found for first set, but adding the additional byte causes no solution to be found
    else:
        break
    
    m = (a + b) // 2

print(f"Part 2: {bytes[m][0]},{bytes[m][1]}")

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
