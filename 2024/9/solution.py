#!/usr/bin/env python3

import datetime
import aoc

solution_start = datetime.datetime.now()

line = list(map(int, next(aoc.input(2024, 9))))

f_id = 0
files = True
original_disk = []
for num in line:
    if files:
        original_disk.extend([f_id] * num)
        f_id += 1
        files = False
    else:
        original_disk.extend([None] * num)
        files = True

# Part 1
disk = original_disk.copy()
a = 0
b = len(disk) - 1

block = None
while a < b:
    while block is None:
        if disk[b] is not None:
#            block = disk.pop()
            block = disk[b]
            disk[b] = None
        b -= 1
    while disk[a] is not None:
        a += 1
    disk[a] = block
    block = None

def checksum(disk):
    return sum([i * block for i, block in enumerate(disk) if block is not None])

print("Part 1:", checksum(disk))

# Part 2
disk = []

blocks, free = line[::2], line[1::2]

for (i, (block, space)) in enumerate(zip(blocks, free)):
    # Fill with file block or free space depending on whether block has been moved
    if block > 0:
        disk += [i] * block
    else:
        disk += [None] * -block
    blocks[i] = 0
    # Fill in free space with file blocks if possible
    while space and any(0 < b <= space for b in blocks):
        for i in reversed(range(len(blocks))):
            if 0 < blocks[i] <= space:
                disk += [i] * blocks[i]
                space -= blocks[i]
                # Make block size negative to indicate it has been moved
                blocks[i] *= -1
    disk += [None] * space

print("Part 2:", checksum(disk))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
