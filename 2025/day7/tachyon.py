from copy import deepcopy

with open('input.txt', 'r') as f:
    grid = [line.strip() for line in f.readlines()]

s = grid[0].find('S')
lasers = set([s])

num_splits = 0
for i, row in enumerate(grid):
    for laser in deepcopy(lasers):
        if row[laser] == '^':
            lasers.remove(laser)
            lasers.add(laser + 1)
            lasers.add(laser - 1)
            num_splits += 1

print(num_splits)