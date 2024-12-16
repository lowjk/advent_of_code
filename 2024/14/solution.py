#!/usr/bin/env python3

import datetime
import aoc
import re
import math
import copy

solution_start = datetime.datetime.now()

class Robot():
    space_width = 101
    space_height = 103

    def __init__(self, p, v):
        self.pos = p
        self.vel = v

    def move(self, steps):
        x = (self.pos[0] + steps * self.vel[0])
        y = (self.pos[1] + steps * self.vel[1])
        self.pos = (x % 101, y % 103)
    
initial_robots = []
for line in aoc.input(2024, 14):
    m = re.match(r"^p=(-?\d+),(-?\d+) v=(-?\d+),(-?\d+)$", line)
    x , y  = int(m.group(1)), int(m.group(2))
    dx, dy = int(m.group(3)), int(m.group(4))
    initial_robots.append(Robot((x, y), (dx, dy)))

robots = copy.deepcopy(initial_robots)

def safety_factor(robots):
    quadrants = [0] * 4
    for robot in robots:
        x, y = robot.pos
        if x < 50 and y < 51:
            quadrants[0] += 1
        elif x > 50 and y < 51:
            quadrants[1] += 1
        elif x < 50 and y > 51:
            quadrants[2] += 1
        elif x > 50 and y > 51:
            quadrants[3] += 1
    return math.prod(quadrants)

safeties = [0] * 103
for i in range(103):
    safeties[i] = safety_factor(robots)
    for robot in robots:
        robot.move(1)

print("Part 1:", safeties[100], end='\r')

seconds = sorted(range(len(safeties)), key=safeties.__getitem__)    # Seconds sorted by safety factor
points_x = list()
points_y = list()

# Patterns occur at cycles of 101 and 103 corresponding to the width and height
# These patterns are found by determining the two lowest safety factors in the first 102 seconds
for i in range(2):
    robots = copy.deepcopy(initial_robots)
    set_x = set()
    set_y = set()
    for robot in robots:
        robot.move(seconds[i])
        x, y = robot.pos
        set_x.add(x)
        set_y.add(y)
    points_x.append(set_x)
    points_y.append(set_y)

a = [-1, -1]
m = [101, 103]
# Determine the seconds in which the 101 and 103 cycles first occur
# Multiply shorter side by 103 and longer side by 101 to equalise distribution
# If the image on seconds[0] has fewer unique x points than y points, then the 101 (width) cycle occurs on that second
# Otherwise, the 101 cycle occurs on seconds[1]
if len(points_x[0]) * 103 < len(points_y[0]) * 101 and len(points_x[1]) * 103 > len(points_y[1]) * 101:
    a[0] = seconds[0]
    a[1] = seconds[1]
else:
    a[0] = seconds[1]
    a[1] = seconds[0]

# Chinese remainder theorem? Increment by first remainder until second modulo holds true
n = a[0]
while n % m[1] != a[1]:
    n += m[0]

def print_image(robots):
    positions = set([robot.pos for robot in robots])
    for i in range(103):
        row = ""
        for j in range(101):
            row += '#' if (j, i) in positions else '.'
        print(row)

robots = initial_robots
for robot in robots:
    robot.move(n)
print_image(robots)

print("Part 1:", safeties[100])
print("Part 2:", n)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
