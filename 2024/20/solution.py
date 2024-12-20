#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

grid = tuple(aoc.input(2024, 20))
S, E = (), ()
for i, row in enumerate(grid):
    for j, c in enumerate(row):
        if c == 'S': S = (i, j)
        if c == 'E': E = (i, j)
        if S and E: break
    if S and E: break

def move(p, d):
    return (p[0] + d[0], p[1] + d[1])

def tile(p):
    return grid[p[0]][p[1]]

def find_path(start, end):
    prev, p = None, start
    while p != end:
        yield p
        for d in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            p_next = move(p, d)
            if tile(p_next) != '#' and p_next != prev:
                prev, p = p, p_next
                break
    yield end

track = {p: t for t, p in enumerate(find_path(S, E))}

# O(n) solution since search area is expanded to a multiple of the grid size
# This multiple is determined by the cheat duration, i.e. the manhattan distance between
# the cheat start and the cheat end, so the search area expands outwards from the cheat
# start by this distance in a diamond shape
# In the case of a cheat duration of 20 pisoseconds, this is 841 times of the grid size
# For a cheat duration of n picoseconds, this can be generalised to 2n(n + 1) + 1
def get_cheat_count(max_duration, min_time_saved=100):
    n = 0
    for cheat_start in track:
        for dx in range(-max_duration, max_duration + 1):
            for dy in range(-(max_duration - abs(dx)), max_duration + 1 - abs(dx)):
                cheat_end = move(cheat_start, (dx, dy))
                if cheat_end not in track:
                    continue
                cheat_duration = abs(dx) + abs(dy)
                old_time = track[cheat_end]
                new_time = track[cheat_start] + cheat_duration
                time_saved = old_time - new_time
                if time_saved >= min_time_saved:
                    n += 1
    return n

print("Part 1:", get_cheat_count(2))
print("Part 2:", get_cheat_count(20))

#def dist(p1, p2):
#    return abs(p2[0] - p1[0]) + abs(p2[1] - p1[1])
#
# Since cheats are the same if they have the same start and end,
# find cheats by comparing positions on the track with every other position
# Ignore adjacent positions
# O(n^2) solution since every element needs to be compared with every other element
#part_2 = 0
#for i in range(len(path) - min_time_saved):
#    for j in range(i + min_time_saved, len(path)):
#        cheat_start = path[i]
#        cheat_end = path[j]
#        duration = dist(cheat_start, cheat_end)
#        time_saved = j - (i + duration)
#        if duration <= 20 and time_saved >= min_time_saved:
#            part_2 += 1
#
#print("Part 2:", part_2)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.seconds}.{solution_runtime.microseconds}s")
