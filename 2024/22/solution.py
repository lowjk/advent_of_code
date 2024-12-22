#!/usr/bin/env python3

import datetime
import aoc
from collections import Counter

solution_start = datetime.datetime.now()

secrets = tuple(map(int, aoc.input(2024, 22)))

def evolve(secret, generations=1):
    def step_1(secret): return secret << 6
    def step_2(secret): return secret >> 5
    def step_3(secret): return secret << 11
    for _ in range(generations):
        for f in (step_1, step_2, step_3):
            secret = (secret ^ f(secret)) & 0xffffff
        yield secret

secret_sum = 0
all_change_seqs = Counter()
for secret in secrets:
    change_seqs = Counter()
    previous_price = secret % 10
    price_changes = [0, 0, 0, 0]
    for i, next_secret in enumerate(evolve(secret, 2000)):
        j = i % 4
        current_price = next_secret % 10
        price_changes[j] = current_price - previous_price
        if i >= 3:
            changes = (price_changes[j - 3],
                       price_changes[j - 2],
                       price_changes[j - 1],
                       price_changes[j]    )
            if changes not in change_seqs:
                change_seqs[changes] = current_price
        previous_price = current_price
    all_change_seqs += change_seqs
    secret_sum += secret

print("Part 1:", secret_sum)
print("Part 2:", max(all_change_seqs.values()))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.seconds}s{solution_runtime.microseconds}µs")
