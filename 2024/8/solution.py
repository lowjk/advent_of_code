#!/usr/bin/env python3

import datetime
import aoc
import itertools

solution_start = datetime.datetime.now()

grid = tuple(aoc.input(2024, 8))
m = len(grid)
n = len(grid[0])

freqs = dict()
for i in range(m):
    for j in range(n):
        if grid[i][j] == '.':
            continue

        freq = grid[i][j]
        if freq in freqs:
            freqs[freq].append((i, j))
        else:
            freqs[freq] = [(i, j)]

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])

def out_of_bounds(p):
    return p[0] < 0 or p[0] >= m or p[1] < 0 or p[1] >= n

def find_antinodes(n1, n2):
    d = sub(n1, n2)

    # Find first two non-node antinodes
    a1 = add(n1, d)
    a2 = sub(n2, d)
    if out_of_bounds(a1):
        a1 = None
    if out_of_bounds(a2):
        a2 = None
    antinodes = [a1, a2] # Always guarantee that nearest antinodes are at index 0 and 1

    # Find remaining non-node antinodes
    if a1 is not None:
        while True:
            a1 = add(a1, d)
            if not out_of_bounds(a1):
                antinodes.append(tuple(a1))
            else:
                break
    if a2 is not None:
        while True:
            a2 = sub(a2, d)
            if not out_of_bounds(a2):
                antinodes.append(tuple(a2))
            else:
                break
    return antinodes

unique_antinodes = set()
unique_antinodes_with_harmonics = set()
for freq, nodes in freqs.items():
    for node1, node2 in itertools.combinations(nodes, 2):
        antinodes = find_antinodes(node1, node2)
        for antinode in antinodes[0:2]:
            if antinode is not None:
                unique_antinodes.add(antinode)
                unique_antinodes_with_harmonics.add(antinode)
        unique_antinodes_with_harmonics.update(antinodes[2:])
    unique_antinodes_with_harmonics.update(nodes)

print("Part 1:", len(unique_antinodes))
print("Part 2:", len(unique_antinodes_with_harmonics))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
