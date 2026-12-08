import fileinput

grid = []
for line in fileinput.input():
    grid.append(line.strip())
tot = 0
for y in range(len(grid)):
    for x1 in range(len(grid[y])):
        for x2 in range(x1 + 1, len(grid[y])):
            if grid[y][x1] == '#' \
               and grid[y][x2] == '#' \
               and x2 - x1 < len(grid) - y \
               and grid[y + (x2 - x1)][x1] == '#' \
               and grid[y + (x2 - x1)][x2] == '#':
                tot += 1
print(tot)


    


    
