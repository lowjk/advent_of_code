#!/usr/bin/env python3

import datetime
import aoc
from collections import defaultdict

solution_start = datetime.datetime.now()

nodes = defaultdict(set)
for line in aoc.input(2024, 23):
    node_a, node_b = line.split('-')
    nodes[node_a].add(node_b)
    nodes[node_b].add(node_a)

trios = set()
for node in nodes:
    neighbours = nodes[node]
    for a in neighbours:
        for b in nodes[a]:
            if b in neighbours:
                trios.add(frozenset((node, a, b)))

print("Part 1:", sum(any(node[0] == 't' for node in trio) for trio in trios))

# Return the largest LAN party for a given node
def dfs(node, clique=None):
    if clique is None:
        clique = set()
    # When a clique node and the provided node are not neighbours, return the clique
    for n in clique:
        if n not in nodes[node]:
            return clique
    # Build up clique with neighbours not part of the existing clique
    for neighbour in nodes[node]:
        if neighbour not in clique:
            clique = max((dfs(neighbour, clique | {node}), clique), key=len)
    return clique

largest_lan_party = max((dfs(node) for node in nodes), key=len)

print("Part 2:", ','.join(sorted(largest_lan_party)))

solution_end = datetime.datetime.now()
solution_runtime = solution_end - solution_start
print(f"Total time: {solution_runtime.microseconds} µs")
