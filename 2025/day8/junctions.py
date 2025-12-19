from math import dist, inf
import numpy as np
import sys
from unionfind import UnionFind
from collections import defaultdict

'''
Goal: connect first 1000 closest pairs,
then return the product of the size (number of nodes) of the three largest circuits

construct adj matrix for each node in the graph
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

# have an edge list of 1000 shortest edges
# find 3 largest trees in this edge list
trees = UnionFind(size=1000)
for d, i, j in flattened[:1000]:
    trees.union(i, j)

roots = defaultdict(int)
for e in trees.parent:
    roots[trees.find(e)] += 1

# print product of top
top3 = sorted(roots.items(), key=lambda x: -x[1])[:3]
p = 1
for e in top3:
    p *= e[1]
print(p)

print("can jpmorgan chase sponsor fimii")
print("yes")