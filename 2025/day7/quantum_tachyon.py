from copy import deepcopy
from collections import defaultdict

with open('input.txt', 'r') as f:
    grid = [line.strip() for line in f.readlines()]

s = grid[0].find('S')
timelines = defaultdict(int) # number of timelines we have at index at any given time
timelines[s] = 1

for i, row in enumerate(grid):
    snapshot = deepcopy(timelines)
    for timeline in snapshot.keys():
        if row[timeline] == '^':
            num_timelines = snapshot[timeline] # num timelines at this index
            timelines[timeline] = 0 # no timelines could possibly be here
            timelines[timeline + 1] += num_timelines
            timelines[timeline - 1] += num_timelines

total_timelines = sum(timelines.values())
print(total_timelines)