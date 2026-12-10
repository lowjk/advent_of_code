#!/usr/bin/env python3

import datetime
import aoc
import heapq
import itertools


solution_start = datetime.datetime.now()


regions = []
robots = {}
shelters = {}
grid = {}
for y, row in enumerate(aoc.input(2026, 10)):
    # Empty line indicating end of region
    if not row:
        regions.append(grid)
        grid = {}
        continue

    # Construct grid, taking note of positions of each robot and shelter,
    # as well as the corresponding region
    for x, tile in enumerate(row):
        p = complex(x, y)
        grid[p] = tile
        if tile == '@':
            robots[p] = grid
        elif tile == 'S':
            shelters[p] = grid
regions.append(grid)


# Part 1
# Use DFS to find the distance from any shelter for part 2
# Puzzle input consists of mazes that are acyclic, so no need to use a set to track visited tiles
def dfs(p, region, distance=0, prev=None):
    for d in (-1, 1, -1j, 1j):
        if p + d == prev or region[p+d] == '#':
            continue
        yield from dfs(p + d, region, distance + 1, p)
    yield p, distance

distances = {p: distance
             for shelter, region in shelters.items()
             for p, distance in dfs(shelter, region)}

product = 1
for region in regions:
    instructions = 0
    for robot in robots:
        if robot not in region:
            continue
        instructions += distances[robot]
    product *= instructions

print(f"Part 1: {product}")


# Part 2
# A* with the heuristic being the distances calculated in part 1
def broadcast(region):
    # Identify robot and shelter pairings in individual regions
    R = tuple(sorted([robot for robot in robots if robot in region], key=lambda p : p.real))
    S = tuple(sorted([shelter for shelter in shelters if shelter in region], key=lambda p : p.real))

    def heuristic(positions):
        return max(distances[p] for p in positions)

    # Use a counter as a tiebreaker since heapq can't compare complex numbers
    count = itertools.count()
    q = [(heuristic(R), 0, next(count), R)]
    seen = set()
    while q:
        _, instructions, _, pos = heapq.heappop(q)
        if pos in seen:
            continue
        seen.add(pos)
        if pos == S:
            return instructions
        for d in (-1, 1, -1j, 1j):
            pos_n = tuple(p + d if region[p+d] != '#' else p for p in pos)
            if pos_n == pos or pos_n in seen:
                continue
            heapq.heappush(q, (instructions + 1 + heuristic(pos_n), instructions + 1, next(count), pos_n))

product = 1
for region in regions:
    product *= broadcast(region)

print(f"Part 2: {product}")


solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
