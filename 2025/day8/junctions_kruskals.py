from math import dist, inf
import numpy as np
import sys
from unionfind import UnionFind
from collections import defaultdict

'''
kruskals time!
'''

with open('input.txt', 'r') as input:
    nodes = [tuple(map(int, line.split(','))) for line in input.readlines()]

# construct adjancency matrix O(v^2)
adj = np.array([[inf for _ in range(len(nodes))] for _ in range(len(nodes))])
for i in range(len(nodes)):
    for j in range(i + 1, len(nodes)):
        # adj[i][j] = distance from i to j
        adj[i][j] = dist(nodes[i], nodes[j])

# flatten + sort adj matrix
flattened = [(val, i, j) for i, row in enumerate(adj) for j, val in enumerate(row)]
flattened.sort()

uf = UnionFind(1000)
# iterate through sorted edges
li, lj = -1, -1
for d, i, j in flattened:
    if uf.find(i) != uf.find(j):
        uf.union(i, j)
        li, lj = i, j

print(nodes[li][0] * nodes[lj][0])

