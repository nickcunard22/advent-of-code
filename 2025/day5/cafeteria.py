ranges = []

def is_fresh(id: int):
    for l, u in ranges:
        if l <= id <= u:
            return True
    return False

with open('input.txt', 'r') as input:
    while line := input.readline().strip():
        ranges.append(tuple(map(int, line.split('-'))))
    
    fresh_count = 0
    while line := input.readline().strip():
        id = int(line)
        if is_fresh(id):
            fresh_count += 1
    
    print(fresh_count)

