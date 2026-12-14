import fileinput
from math import sqrt, ceil
from collections import defaultdict

lights = defaultdict(list)
for line in fileinput.input():
    v, nbs = line.strip().split("-", 1)
    v = int(v)
    for n in nbs.split(","):
        n = int(n)
        if v not in lights[n]:
            lights[n].append(v)
        if n not in lights[v]:
            lights[v].append(n)

# determine dimensions
dim = int(sqrt(len(lights)))
grid = [[0] * dim for _ in range(dim)]
# fill in corner
for c in lights:
    if len(lights[c]) == 2:
        break
grid[0][0] = c
grid[0][1] = lights[c].pop()
grid[1][0] = lights[c].pop()
# fill in left
for i in range(2, dim):
    for n in lights[grid[i - 1][0]]:
        if len(lights[n]) == 3 and grid[i - 2][0] != n:
            break
    grid[i][0] = n
# fill in top
for i in range(2, dim):
    for n in lights[grid[0][i - 1]]:
        if len(lights[n]) == 3 and grid[0][i - 2] != n:
            break
    grid[0][i] = n
# fill in interior
for i in range(1, dim):
    for j in range(1, dim):
        for n in lights[grid[i - 1][j]]:
            if n in lights[grid[i][j - 1]] \
               and grid[i - 1][j - 1] != n:
                break
        grid[i][j] = n
for i in range(0, dim):
    for j in range(0, dim):
        if grid[i][j] == 1:
            print(f'1: {i},{j}')
        elif grid[i][j] == 2:
            print(f'2: {i},{j}')
        elif grid[i][j] == 3:
            print(f'3: {i},{j}')
        elif grid[i][j] == 2026:
            print(f'2026: {i},{j}')
