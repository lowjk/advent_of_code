#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

grid = tuple(aoc.input(2024, 6))

m = len(grid)
n = len(grid[0])

dirs = {'^': (-1,  0),
        '>': ( 0,  1),
        'v': ( 1,  0),
        '<': ( 0, -1)}
pos = tuple()
dir = tuple()
for i in range(m):
    for j in range(n):
        if grid[i][j] in ['<', '>', '^', 'v']:
            pos = (i, j)
            dir = dirs[grid[i][j]]
            break
    if pos:
        break

def out_of_bounds(p):
    return p[0] < 0 or p[1] < 0 or p[0] >= m or p[1] >= n

def rot270(d):
    return (d[1], -d[0])

def move(p, d):
    return (p[0] + d[0], p[1] + d[1])

def move_guard(pos, dir, history=None, visited=None, obstacles=None, unique_obstacles=None, to_place=1):
    if history is None:
        history = set()
    if visited is None:
        visited = set()
    if obstacles is None:
        obstacles = set()
    if unique_obstacles is None:
        unique_obstacles = set()
    while True:
        if (pos, dir) in history:
            unique_obstacles.add(frozenset(obstacles))
            return (visited, unique_obstacles)
        
        history.add((pos, dir))
        visited.add(pos)
        
        next_pos = move(pos, dir)
        
        if out_of_bounds(next_pos):
            return (visited, unique_obstacles)
        
        if grid[next_pos[0]][next_pos[1]] == '#' or next_pos in obstacles:
            dir = rot270(dir)
            next_pos = pos
        
        if to_place > 0 and next_pos != pos and next_pos not in visited:
            move_guard(pos, rot270(dir), history.copy(), visited.copy(), obstacles | {next_pos}, unique_obstacles, to_place - 1)

        pos = next_pos

(visited, obstacles) = move_guard(pos, dir)

#for i in range(m):
#    for j in range(n):
#        if frozenset({(i, j)}) in obstacles:
#            print('O', end="")
#        else:
#            print(grid[i][j], end="")
#    print()

print("Part 1:", len(visited))
print("Part 2:", len(obstacles))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
