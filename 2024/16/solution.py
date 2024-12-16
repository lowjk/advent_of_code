#!/usr/bin/env python3

import datetime
import aoc
import heapq

solution_start = datetime.datetime.now()

S = (-1, -1)
E = (-1, -1)
tiles = set()
m = 0
n = 0
for i, line in enumerate(aoc.input(2024, 16)):
    m = i + 1
    for j, c in enumerate(line):
        n = j + 1
        if c == '#':
            continue
        tiles.add((i, j))
        if c == 'S':
            S = (i, j)
        elif c == 'E':
            E = (i, j)

dirs = ((0, 1), (1, 0), (0, -1), (-1, 0))
best_scores = dict()
best_score = float('inf')
path = dict()
paths = list()
queue = [(0, S, (0, 1), id(path), path)]
while queue:
    (score, p, prev_d, _, path) = heapq.heappop(queue)
    # Terminate search if score exceeds best score
    if score > best_score:
        break
    # Keep track of best score for a given tile and direction. Ignore tile if current score exceeds best score for that tile and direction
    if (p, prev_d) in best_scores and score > best_scores[(p, prev_d)]:
        continue
    best_scores[(p, prev_d)] = score
    # Add path to paths list if end is reached, update best score for first path found
    if p == E:
        best_score = min(score, best_score)
        path[p] = prev_d
        paths.append(path)
        continue
    for d in dirs:
        p_next = (p[0] + d[0], p[1] + d[1])
        if p_next not in tiles or prev_d == (-d[0], -d[1]):
            continue
        new_score = score + 1 + 1000 * (prev_d != d)
        # Only explore next tile if score for next tile is optimal
        if (p_next, d) not in best_scores or new_score <= best_scores[(p_next, d)]:
            new_path = path.copy()
            new_path[p] = d
            heapq.heappush(queue, (new_score, p_next, d, id(new_path), new_path))

def print_part1():
    for i in range(m):
        row = ""
        for j in range(n):
            if (i, j) == S:
                row += "\x1b[1mS\x1b[0m"
            elif (i, j) == E:
                row += "\x1b[1mE\x1b[0m"
            elif (i, j) in paths[0]:
                row += {(0, 1): '>', (1, 0): 'v', (0, -1): '<', (-1, 0): '^'}[paths[0][(i, j)]]
            elif (i, j) in tiles:
                row += '.'
            else:
                row += '#'
        print(row)

# print_part1()
print("Part 1:", best_score)

tiles_on_best_paths = set()
for path in paths:
    tiles_on_best_paths |= set(path.keys())

def print_part2():
    for i in range(m):
        row = ""
        for j in range(n):
            if (i, j) in tiles_on_best_paths:
                row += 'O'
            elif (i, j) in tiles:
                row += '.'
            else:
                row += '#'
        print(row)

# print_part2()
print("Part 2:", len(tiles_on_best_paths))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
