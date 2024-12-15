#!/usr/bin/env python3

import datetime
import aoc
import itertools

solution_start = datetime.datetime.now()

grid = tuple(aoc.input(2024, 12))
m = len(grid)
n = len(grid[0])

class Region():
    def __init__(self):
        self.plots = set()
        self.perimeter = 0

    def adjacent(self, p):
        for d in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            yield (p[0] + d[0], p[1] + d[1])
    
    def add(self, plot):
        self.plots.add(plot)
        self.perimeter += 4
        for neighbour in self.adjacent(plot):
            if neighbour in self.plots:
                self.perimeter -= 2

def move(p, d):
    return (p[0] + d[0], p[1] - d[1])

def tile(p):
    return grid[p[0]][p[1]]

unexplored = set(itertools.product(range(m), range(n)))

regions = []
while unexplored:
    # Get a random plot
    plots = [next(iter(unexplored))]
    region = Region()

    # Explore the region associated with that plot
    while plots:
        plot = plots.pop()

        if plot not in unexplored:
            continue
        unexplored.remove(plot)
        
        # Add plot to region
        region.add(plot)

        # Find adjacent plots
        for dir in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            adjacent = move(plot, dir)
            if adjacent in unexplored and tile(adjacent) == tile(plot):
                plots.append(adjacent)

    regions.append(region)

print("Part 1:", sum([len(region.plots) * region.perimeter for region in regions]))

# The number of sides is equal to the number of corners
# A single corner can be found if a 2x2 window of the map contains only 1 or 3 plots of a region, such as
# OO or O.
# O. or ..
# A special case for shapes with diagonal corners
# OOOO
# OO.O
# O.OO
# OOOO

total_price = 0
for region in regions:
    windows = set()
    for plot in region.plots:
        # Create 2x2 windows for each plot
        window_top_left     = (move(plot, (-1, -1)), move(plot, (-1,  0)), move(plot, ( 0, -1)),                 plot)
        window_top_right    = (move(plot, (-1,  0)), move(plot, (-1,  1)),                 plot, move(plot, ( 0,  1)))
        window_bottom_left  = (move(plot, ( 0, -1)),                 plot, move(plot, ( 1, -1)), move(plot, ( 1,  0)))
        window_bottom_right = (                plot, move(plot, ( 0,  1)), move(plot, ( 1,  0)), move(plot, ( 1,  1)))
        windows.update({window_top_left, window_top_right, window_bottom_left, window_bottom_right})
    corners = 0
    for window in windows:
        plots_in_window = set(window).intersection(region.plots)
        if len(plots_in_window) in [1, 3]:
            corners += 1
        elif len(plots_in_window) == 2:
            plots = iter(plots_in_window)
            a = next(plots)
            b = next(plots)
            # Diagonally opposed
            if (abs(a[0] - b[0]), abs(a[1] - b[1])) == (1, 1):
                corners += 2
    total_price += len(region.plots) * corners

print("Part 2:", total_price)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
