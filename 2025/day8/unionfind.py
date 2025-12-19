'''
AI generated UnionFind class. I was too lazy to rewrite this
'''

class UnionFind:
    def __init__(self, size):
        # Initialize parent array, each element is its own parent initially
        self.parent = list(range(size))
        # Initialize size array to track the size of each set (used for union by size)
        self.sz = [1] * size

    def find(self, i):
        # Find the root of the set containing element i
        if self.parent[i] == i:
            return i
        # Path compression: make the element point directly to the root
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        # Find the roots of the sets containing i and j
        root_i = self.find(i)
        root_j = self.find(j)

        # If they are already in the same set, do nothing
        if root_i != root_j:
            # Union by size: attach the smaller tree under the root of the larger tree
            if self.sz[root_i] < self.sz[root_j]:
                root_i, root_j = root_j, root_i # Swap to ensure root_i is the larger tree
            self.parent[root_j] = root_i
            self.sz[root_i] += self.sz[root_j]
            return True # Merged successfully
        return False # Already in the same set
