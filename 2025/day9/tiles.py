with open('input.txt', 'r') as input:
    coords = [tuple(map(int, line.split(','))) for line in input.readlines()]

max_area = 0
for i in range(len(coords)):
    for j in range(i + 1, len(coords)):
        x1, y1 = coords[i]
        x2, y2 = coords[j]
        area = (abs(y2 - y1) + 1) * (abs(x2 - x1) + 1)
        max_area = max(area, max_area)

print(max_area)