def solve_first(data):
    map = [[c for c in x] for x in data.strip().split('\n')]

    count = 0

    for size in range(1,len(map)):
        for x in range(len(map)-size):
            for y in range(len(map[x])-size):
                if map[x][y] == map[x+size][y] == map[x][y+size] == map[x+size][y+size] == '#':
                    count += 1

    return count

def solve_second(data):
    map = [[c for c in x] for x in data.strip().split('\n')]
    
    count = 0

    for x1 in range(len(map)):
        for y1 in range(len(map[x1])):
            for x2 in range(x1+1, len(map)):
                for y2 in range(y1,len(map[x1])):
                    x3 = x2 - (y2 -y1)
                    y3 = y2 + (x2 - x1)
                    x4 = x3 - (y3 -y2)
                    y4 = y3 + (x3 - x2)

                    if 0 <= x3 < len(map) and 0 <= y3 < len(map[x3]) and 0 <= x4 < len(map) and 0 <= y4 < len(map[x4]):
                        if map[x1][y1] == map[x2][y2] == map[x3][y3] == map[x4][y4] == '#':
                            print(f"({x1},{y1}) ({x2},{y2}) ({x3},{y3}) ({x4},{y4})")
                            count += 1

    return count