with open('input.txt', 'r') as input:
    ranges = []
    while line := input.readline().strip():
        ranges.append(tuple(map(int, line.split('-'))))
    
    ranges.sort(key=lambda x: (x[0], x[1])) # sort by lower bound, then upper bound
    
    fresh = 0
    pu = None
    for l, u in ranges:
        if pu and l <= pu: # if overlap
            if u - pu > 0:
                fresh += u - pu
            pu = max(pu, u)
        else: # no overlap
            fresh += u - l + 1
            pu = u

    print(fresh)
