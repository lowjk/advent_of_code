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
queue = [(0, S, (0, 1))]
while queue:
    (score, p, prev_d) = heapq.heappop(queue)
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
        continue
    for d in dirs:
        p_next = (p[0] + d[0], p[1] + d[1])
        if p_next not in tiles or prev_d == (-d[0], -d[1]):
            continue
        if d != prev_d:
            best_scores[(p, d)] = min(best_scores[(p, d)], score + 1000) if (p, d) in best_scores else score + 1000
        new_score = score + 1 + 1000 * (prev_d != d)
        # Only explore next tile if score for next tile is optimal
        if (p_next, d) not in best_scores or new_score <= best_scores[(p_next, d)]:
            heapq.heappush(queue, (new_score, p_next, d))

print("Part 1:", best_score)

# Backtrack from the end to find the path, only accepting tiles if they have a best score of -1 or -1001 from the previous tile
queue = [(E, d) for d in dirs if (E, d) in best_scores and best_scores[(E, d)] == best_score]
visited = set()
unique = set()
while queue:
    p, d = queue.pop()
    if p in visited:
        continue
    visited.add((p, d))
    unique.add(p)
    score = best_scores[(p, d)]
    for d_prev in dirs:
        p_prev = (p[0] - d[0], p[1] - d[1])
        # Reverse or not optimal
        if d_prev == (-d[0], -d[1]) or (p_prev, d_prev) not in best_scores:
            continue
        if ((d_prev == d and best_scores[(p_prev, d_prev)] == score - 1) or # Straight
            (best_scores[(p_prev, d_prev)] == score - 1001)):               # Perpendicular
            queue.append((p_prev, d_prev))

print("Part 2:", len(unique))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
