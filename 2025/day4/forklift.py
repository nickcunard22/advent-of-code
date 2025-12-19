DIRECTIONS = [(0, 1), (1, 1), (1, 0), (1, -1), 
              (0, -1), (-1, -1), (-1, 0), (-1, 1)]

def remove_paper(grid):
    num_removed = 0
    for i, row in enumerate(grid):
        for j, square in enumerate(row):
            if square == '@':
                neighbor_count = 0
                for I, J in DIRECTIONS:
                    ni, nj = i + I, j + J
                    if 0 <= ni < len(row) and 0 <= nj < len(grid):
                        if grid[ni][nj] == '@':
                            neighbor_count += 1
                if neighbor_count < 4:
                    grid[i][j] = '.' # remove
                    num_removed += 1
    return num_removed

                    
with open('input.txt', 'r') as input:
    grid = [[c for c in line.strip()] for line in input.readlines()]
    total_removed = 0
    while removed := remove_paper(grid):
        total_removed += removed
        print(removed)
    print(total_removed)