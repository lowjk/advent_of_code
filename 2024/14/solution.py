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
quadrants = [0] * 4
for robot in robots:
    robot.move(100)
    x, y = robot.pos
    if x < 50 and y < 51:
        quadrants[0] += 1
    elif x > 50 and y < 51:
        quadrants[1] += 1
    elif x < 50 and y > 51:
        quadrants[2] += 1
    elif x > 50 and y > 51:
        quadrants[3] += 1

print("Part 1:", math.prod(quadrants), end='\r')

def variance(robots):
    positions = [robot.pos for robot in robots]
    mean = tuple(map(lambda a: sum(a) / len(a), zip(*positions)))
    return sum(math.dist(pos, mean) for pos in positions)

def print_image(robots):
    positions = set([robot.pos for robot in robots])
    for x in range(101):
        for y in range(103):
            if (x, y) in positions:
                print('#', end="")
            else:
                print('.', end="")
        print()

initial_variance = variance(robots)
robots = initial_robots

seconds = 0
image_seconds = None
# Robot positions cycle every 101 * 103 seconds
for _ in range(101 * 103):
    seconds += 1
    for robot in robots:
        robot.move(1)
    # Assume that robots are randomly distributed when a christmas tree is not formed
    # The variance of each robots distance from the mean distance should be
    # significantly lower than the initial variance
    # From testing, when the christmas tree is found, variance is roughly 1.9 times
    # lower than initial variance
    # Lowest non-christmas tree variance only goes to around 1.37 times lower than 
    # the initial variance
    # Hence, this tolerance uses 1.7 which is between both thresholds
    if variance(robots) < initial_variance / 1.7:
        print_image(robots)
        image_seconds = seconds
        # input()
        break

print("Part 1:", math.prod(quadrants))
print("Part 2:", image_seconds)


solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
