import re

shapes = []
shape_areas = []

def solve(x, y, presents) -> bool:
    area = x * y

    present_area = sum([present * shape_areas[i] for i, present in enumerate(presents)])

    return present_area <= area # absolute tomfoolery


def compute_shape_areas(shapes) -> list[int]:
    # awful oneliner my beloved
    return [sum([1 for row in shape for square in row if square == '#']) for shape in shapes]


with open('input.txt', 'r') as f:
    while re.fullmatch(r'\d:', line := f.readline().strip()):
        shape = []
        while line := f.readline().strip():
            shape.append(line)
        shapes.append(tuple(shape))

    shape_areas = compute_shape_areas(shapes)

    valid_count = 0
    while line:
        m = re.match(r'(\d+)x(\d+): ((?:\d+\s*){6})', line)

        x, y = int(m[1]), int(m[2])
        presents = list(map(int, m[3].split(' ')))
        
        if solve(x, y, presents):
            valid_count += 1

        line = f.readline().strip()
    
    print(valid_count)
