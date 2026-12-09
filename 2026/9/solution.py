#!/usr/bin/env python3

import datetime
import aoc


solution_start = datetime.datetime.now()


# Based off solution provided here
# https://www.reddit.com/r/adventofcode/comments/1yghwul/2026_day_9_solutions/19tupkd3xrssj/

U, D, L, R = -1j, 1j, -1, 1
connections = {'|': {U, D},
               '-': {L, R},
               'F': {D, R},
               '7': {D, L},
               'L': {U, R},
               'J': {U, L},
               '.': {U, D, L, R},
               '#': set()}

# Build grid by defining the possible connections of each tile
grid = {}
for y, row in enumerate(aoc.input(2026, 9)):
    for x, tile in enumerate(row):
        p = complex(x, y)
        grid[p] = {p + d for d in connections[tile]}

# Trim the connections by removing connections that lie outside the grid
for p in grid:
    grid[p] = {q for q in grid[p] if q in grid}


def deduce(part):
    """Deduce traces from connections"""
    # Iterate until there no changes
    prev = {}
    while prev != grid:
        prev = grid.copy()

        for p in grid:
            # Trace deduced
            if len(grid[p]) == 2:
                continue

            # Trim connection if potential connection no longer lists position as a connection
            grid[p] = {q for q in grid[p] if p in grid[q]}
            
            # Check how many potential connections have already been deduced
            done = {q for q in grid[p] if len(grid[q]) == 2}

            # 2 connections are known traces, so the trace at the current position is found
            if len(done) == 2:
                grid[p] = done

            # Part 2 exclusive
            # Only 1 connection is a known trace
            if len(done) == 1 and part == 2:
                a, (b,) = p, done

                # Follow the known trace and its connections if they are also known
                while len(grid[b]) == 2:
                    a, (b,) = b, grid[b] - {a}

                # Eliminate the destination from any connections the current position might have
                # as it will form a closed loop
                grid[p] -= {b}


def time_to_print():
    cost = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    time = 0
    for p in grid:
        for trace in connections:
            if connections[trace] == {q - p for q in grid[p]}:
                x = int(p.real)
                y = int(p.imag)
                position_factor = 1 + 1000 * x + y
                time += cost.get(trace, 0) * position_factor
    return time


deduce(1)
print(f"Part 1: {time_to_print()}")

deduce(2)
print(f"Part 2: {time_to_print()}")


solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
