#!/usr/bin/env python3

import datetime
import aoc
import itertools
from collections import defaultdict

solution_start = datetime.datetime.now()

codes = tuple(aoc.input(2024, 21))

numpad = {'7': (0, 0), '8': (0, 1), '9': (0, 2),
          '4': (1, 0), '5': (1, 1), '6': (1, 2),
          '1': (2, 0), '2': (2, 1), '3': (2, 2),
                       '0': (3, 1), 'A': (3, 2)}

dirpad = {             '^': (0, 1), 'A': (0, 2),
          '<': (1, 0), 'v': (1, 1), '>': (1, 2)}

def displacement(a, b):
    return (b[0] - a[0], b[1] - a[1])

def get_steps(d):
    if d[0] < 0: vert = '^' * -d[0]
    else       : vert = 'v' *  d[0]
    if d[1] < 0: hori = '<' * -d[1]
    else       : hori = '>' *  d[1]
    return vert, hori

button_pairs = dict()

# Get the optimal solutions for each button pair
# Prioritise the left arrow key whenever possible, since it is the most expensive to move to
# https://www.reddit.com/r/adventofcode/comments/1hj7f89/2024_day_21_part_1_found_a_rule_to_make_it_work/
def gen_sequences(buttons, pad):
    for a, b in itertools.product(buttons, repeat=2):
        d = displacement(pad[a], pad[b])
        vert, hori = get_steps(d)
        # Rearrange button sequences
        if ((a == '0' and d[1] == -1) or
            (a == 'A' and d[1] == -2) or
            (a == '^' and d[1] == -1)):
            sequence = vert + hori
        else:
            sequence = hori + vert
        next_pairs = defaultdict(int)
        for key_1, key_2 in zip('A' + sequence, sequence + 'A'):
            next_pairs[key_1 + key_2] += 1
        #for i in range(len(sequence) - 1):
        #    pair = sequence[i] + sequence[i + 1]
        #    next_pairs[pair] += 1
        button_pairs[a + b] = next_pairs

gen_sequences("0123456789A", numpad)
gen_sequences("<>v^A", dirpad)

part_1 = 0
part_2 = 0
for code in codes:
    lengths = [len(code)]
    num = int(code[:-1])
    code = 'A' + code
    seq = defaultdict(int)
    for i in range(len(code) - 1):
        pair = code[i] + code[i + 1]
        seq[pair] += 1
    
    for _ in range(1 + 25):
        next_seq = defaultdict(int)
        for pair in seq:
            count = seq[pair]
            next_pairs = button_pairs[pair]
            for next_pair in next_pairs:
                next_seq[next_pair] += count * next_pairs[next_pair]
        seq = next_seq
        lengths.append(sum(seq.values()))
    
    part_1 += num * lengths[3]
    part_2 += num * lengths[26]
    
print("Part 1:", part_1)
print("Part 2:", part_2)

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
