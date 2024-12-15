#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

lines = aoc.input(2024, 15)
grid = list()
grid_p2 = list()
robot = (0, 0)
robot_p2 = (0, 0)
m = 0
n = 0
while line:= next(lines):
    row = []
    row_p2 = []
    n = 0
    for c in line:
        row.append(c)
        if c == '.':
            row_p2.extend(['.', '.'])
        elif c == 'O':
            row_p2.extend(['[', ']'])
        elif c == '#':
            row_p2.extend(['#', '#'])
        else:
            robot = (m, n)
            robot_p2 = (m, 2 * n)
            row_p2.extend(['@', '.'])
        n += 1
    grid.append(row)
    grid_p2.append(row_p2)
    m += 1

def move(p, d):
    return (p[0] + d[0], p[1] + d[1])

def tile(p):
    return grid[p[0]][p[1]]

dir_map = {'>': (0, 1), 'v': (1, 0), '<': (0, -1), '^': (-1, 0)}
directions = [line for line in lines]
for line in directions:
    for arrow in line:
        dir = dir_map[arrow]
        next_pos = move(robot, dir)
        if tile(next_pos) == '#':
            continue
        elif tile(next_pos) == 'O':
            next_free_space = next_pos
            while tile(next_free_space) == 'O':
                next_free_space = move(next_free_space, dir)
            if tile(next_free_space) == '#':
                continue
            else:
                grid[next_free_space[0]][next_free_space[1]] = 'O'
                grid[next_pos[0]][next_pos[1]] = '.'
        # grid[robot[0]][robot[1]] = '.'
        robot = next_pos
        # grid[robot[0]][robot[1]] = '@'

def gps(grid, box='O'):
    total = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == box:
                total += 100 * i + j
    return total

print("Part 1:", gps(grid))

grid = grid_p2
robot = robot_p2
n = 2 * n

for line in directions:
    for arrow in line:
        dir = dir_map[arrow]
        next_pos = move(robot, dir)
        if tile(next_pos) == '#':
            continue
        elif tile(next_pos) in ('[', ']'):
            # Check horizontally
            if arrow in ('<', '>'):
                free = next_pos
                while tile(free) in ('[', ']'):
                    free = move(free, dir)
                if tile(free) == '#':
                    continue
                else:
                    grid[free[0]][free[1]] = ']' if tile(next_pos) == '[' else '['
                    grid[next_pos[0]][next_pos[1]] = '.'
                    repl = move(next_pos, dir)
                    while repl != free:
                        grid[repl[0]][repl[1]] = ']' if tile(repl) == '[' else '['
                        repl = move(repl, dir)
            # Check vertically
            else:
                def get_box(p: tuple[int, int]):
                    if tile(p) == '[':
                        return p, move(p, (0, 1))
                    else:
                        return p, move(p, (0, -1))
                boxes = set(get_box(next_pos))
                all_boxes = list()
                wall_found = False
                # Find all boxes that can be pushed
                while boxes and not wall_found:
                    # Check next row of boxes
                    next_boxes = set()
                    for box in boxes:
                        adjacent = move(box, dir)
                        if tile(adjacent) == '#':
                            wall_found = True
                            break
                        elif tile(adjacent) in ('[', ']'):
                            next_boxes.update(get_box(adjacent))
                        all_boxes.append(box)   # Add box to total list of boxes found
                    boxes = next_boxes

                # Wall encountered. Don't move anything
                if wall_found:
                    continue

                # Otherwise, no more boxes are found. Begin moving
                for box in reversed(all_boxes):
                    p = move(box, dir)
                    grid[p[0]][p[1]] = tile(box)
                    grid[box[0]][box[1]] = '.'

        # grid[robot[0]][robot[1]] = '.'
        robot = next_pos
        # grid[robot[0]][robot[1]] = '@'

print("Part 2:", gps(grid, '['))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
