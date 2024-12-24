#!/usr/bin/env python3

import datetime
import aoc
import re

solution_start = datetime.datetime.now()

lines = aoc.input(2024, 24)

wires = dict()
while line:= next(lines):
    wire, value = line.split(": ")
    wires[wire] = int(value)

max_z = 0
for line in lines:
    match = re.match(r"^([a-z0-9]{3}) (XOR|AND|OR) ([a-z0-9]{3}) -> ([a-z0-9]{3})$", line)
    if match:
        in_1 = match.group(1)
        logic = match.group(2)
        in_2 = match.group(3)
        out = match.group(4)
        wires[out] = (logic, in_1, in_2)
        if out[0] == 'z':
            max_z = max(max_z, int(out[1:]))
    else:
        raise ValueError(f"No gate logic found: {line}")

def wire_value(wire):
    if wire[0] in "xy":
        return wires[wire]
    logic, in_1, in_2 = wires[wire]
    if   logic == "AND": return wire_value(in_1) & wire_value(in_2)
    elif logic == "OR" : return wire_value(in_1) | wire_value(in_2)
    elif logic == "XOR": return wire_value(in_1) ^ wire_value(in_2)
    else: raise ValueError(f"Invalid logical operation: {logic}")

def find_z():
    z = 0
    for i in range(max_z + 1):
        z_bit = f"z{i:02}"
        z += wire_value(z_bit) * (1 << i)
    return z

print("Part 1:", find_z())

# https://www.reddit.com/r/adventofcode/comments/1hla5ql/2024_day_24_part_2_a_guide_on_the_idea_behind_the/
# Find operations that break the following rules:
# 1) If the output of a gate is z, then the operation has to be XOR unless it is the last bit.
# 2) If the output of a gate is not z and the inputs are not x, y then it has to be AND / OR, but not XOR.
rule_1_breakers = list()
rule_2_breakers = list()
for wire in wires:
    if wire[0] == 'z':
        z_bit = int(wire[1:])
        if z_bit == max_z:  # Final carry bit
            continue
        logic, _, _ = wires[wire]
        if logic != "XOR":
            rule_1_breakers.append(wire)
    elif wire[0] not in "xy":
        logic, in_1, in_2 = wires[wire]
        if in_1[0] not in "xy" and in_2[0] not in "xy" and logic == "XOR":
            rule_2_breakers.append(wire)

def find_swap(z_wire, rule_2s):
    next_z_wire = f"z{(int(z_wire[1:]) + 1):02}"
    queue = [next_z_wire]
    while queue:
        wire = queue.pop(0)
        _, in_1, in_2 = wires[wire]
        if in_1 in rule_2s: return in_1
        if in_2 in rule_2s: return in_2
        if in_1 in "xy" or in_2 in "xy": continue
        queue.append(in_1)
        queue.append(in_2)
    return None

for z in rule_1_breakers:
    swap = find_swap(z, rule_2_breakers)
    wires[z], wires[swap] = wires[swap], wires[z]

x = 0
y = 0
for i in range(max_z):
    x_bit = f"x{i:02}"
    y_bit = f"y{i:02}"
    x += wires[x_bit] * (1 << i)
    y += wires[y_bit] * (1 << i)

expected_z = x + y
actual_z = find_z()
difference = expected_z ^ actual_z
target_bit = bin(difference)[2:].count('0')
x_swap = f"x{target_bit:02}"
y_swap = f"y{target_bit:02}"

ops = list(wires.values())
wires_list = list(wires.keys())
def find_wire(logic, in_1, in_2):
    if (logic, in_1, in_2) in ops:
        return wires_list[ops.index((logic, in_1, in_2))]
    else:
        return wires_list[ops.index((logic, in_2, in_1))]

wire_1, wire_2 = find_wire("AND", x_swap, y_swap), find_wire("XOR", x_swap, y_swap)
wires[wire_1], wires[wire_2] = wires[wire_2], wires[wire_1]
assert(find_z() == expected_z)

swapped_wires = rule_1_breakers + rule_2_breakers + [wire_1, wire_2]
swapped_wires.sort()

print("Part 2:", ','.join(swapped_wires))
solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
