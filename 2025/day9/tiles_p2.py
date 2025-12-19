with open('input.txt', 'r') as input:
    coords = [tuple(map(int, line.split(','))) for line in input.readlines()]

# The Polygon can be split into vertical and horizontal lines
# if our rectangle intersects any of these lines, its not valid

verticals = {} # map x value to two y values (line segment)
horizontals = {} # map y value to two x values (line segment)
for x, y in coords: # O(n * hash)
    if x in verticals.keys():
        if None in verticals[x][-1]:
            verticals[x][-1] = (verticals[x][-1][0], y)
        else:
            verticals[x].append((y, None))  
    else:
        verticals[x] = [(y, None)] 

    if y in horizontals.keys():
        if None in horizontals[y][-1]:
            horizontals[y][-1] = (horizontals[y][-1][0], x)
        else:
            horizontals[y].append((x, None))  
    else:
        horizontals[y] = [(x, None)]  
     

def raycast(x, y):
    '''
    given a point (x, y), raycast it right to determine if its in our polygon
    '''
    inside = False

    for x0, lines in verticals.items():
        for v1, v2, in lines:
            if x == x0 and min(v1, v2) <= y <= max(v1, v2):
                return True
            
            if x0 > x and min(v1, v2) <= y < max(v1, v2):
                inside = not inside  # toggle 
    
    return inside


def rectangle_inside(x1, y1, x2, y2):
    '''
    check if a rectangle is inside the polygon

    it is under two conditions:
    1. none of its edges intersect with the polygons' edges
    2. it passes the point in polygon test for each corner of the rectangle (raycasting)
    '''
    xmin, xmax = sorted((x1, x2))
    ymin, ymax = sorted((y1, y2))

    # check intersections with vertical lines
    for x, lines in verticals.items():
        for v1, v2, in lines:
            vmin, vmax = sorted((v1, v2))
            if xmin < x < xmax and vmin < y1 < vmax: # y1 line
                return False
            if xmin < x < xmax and vmin < y2 < vmax: # y2 line
                return False
    
    # check intersections with horizontal lines
    for y, lines in horizontals.items():
        for h1, h2 in lines:
            hmin, hmax = sorted((h1, h2))
            if ymin < y < ymax and hmin < x1 < hmax: # x1 line
                return False
            if ymin < y < ymax and hmin < x2 < hmax: # x2 line
                return False

    # raycast from all 4 corners  
    return all( (raycast(x1, y1), raycast(x1, y2), raycast(x2, y1), raycast(x2, y2)) )


max_area = 0
for i in range(len(coords)): # O(n^3)
    for j in range(i + 1, len(coords)):
        x1, y1 = coords[i]
        x2, y2 = coords[j]
        if rectangle_inside(x1, y1, x2, y2):
            area = (abs(y2 - y1) + 1) * (abs(x2 - x1) + 1)
            # print(f'valid rectangle {x1, y1}, {x2, y2} found with area {area}')
            if area > max_area:
                max_area = area
                # print(f'new max found: {x1, y1}, {x2, y2} with area {area}')
        # else:
        #     print(f'invalid rectangle {x1, y1}, {x2, y2}')

print(max_area)