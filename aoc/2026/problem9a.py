import fileinput
from enum import IntFlag, auto

class Dir(IntFlag):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()

offs = ((-1, 0), (1, 0), (0, -1), (0, 1))
grid = []
nrows, ncols = 0, 0
with fileinput.input() as fin:
    for line in fin:
        line = line.strip()
        if fin.isfirstline():
            grid.append(['#'] * (len(line) + 4))
            grid.append(['#'] * (len(line) + 4))
        grid.append(['#', '#'] + list(line) + ['#', '#'])
        nrows += 1
    grid.append(['#'] * (len(line) + 4))
    grid.append(['#'] * (len(line) + 4))
    ncols = len(line)
stk = []
for y in range(1, nrows + 3):
    for x in range(1, ncols + 3):
        if grid[y][x] != '.':
            stk.append((y, x))

c = { Dir.LEFT | Dir.RIGHT : '-',
      Dir.UP | Dir.DOWN : '|',
      Dir.DOWN | Dir.RIGHT : 'F',
      Dir.DOWN | Dir.LEFT : '7',
      Dir.UP | Dir.RIGHT : 'L',
      Dir.UP | Dir.LEFT : 'J' }
        
while stk:
    y, x = stk.pop()
    for dy, dx in offs:
        ny = y + dy
        nx = x + dx
        if grid[ny][nx] != '.':
            continue
        cin = 0
        cout = 0
        # up
        if grid[ny - 1][nx] == '.':
            cout |= Dir.UP
        elif grid[ny - 1][nx] == '|' \
             or grid[ny - 1][nx] == '7' \
             or grid[ny - 1][nx] == 'F':
            cin |= Dir.UP
        # down
        if grid[ny + 1][nx] == '.':
            cout |= Dir.DOWN
        elif grid[ny + 1][nx] == '|' \
             or grid[ny + 1][nx] == 'J' \
             or grid[ny + 1][nx] == 'L':
            cin |= Dir.DOWN
        # left
        if grid[ny][nx - 1] == '.':
            cout |= Dir.LEFT
        elif grid[ny][nx - 1] == '-' \
             or grid[ny][nx - 1] == 'L' \
             or grid[ny][nx - 1] == 'F':
            cin |= Dir.LEFT
        # right
        if grid[ny][nx + 1] == '.':
            cout |= Dir.RIGHT
        elif grid[ny][nx + 1] == '-' \
             or grid[ny][nx + 1] == 'J' \
             or grid[ny][nx + 1] == '7':
            cin |= Dir.RIGHT
            
        if cin in c:
            grid[ny][nx] = c[cin]
            stk.append((ny, nx))
        elif cin | cout in c:
            grid[ny][nx] = c[cin | cout]
            stk.append((ny, nx))
    
t = { '.' : 0, '#' : 0, '|' : 2, '-' : 3, 'F' : 5, '7' : 7, 'L' : 11, 'J' : 13 }
tot = 0
for y in range(2, nrows + 2):
    for x in range(2, ncols + 2):
        pf = 1 + (x - 2) * 1000 + (y - 2)
        tot += t[grid[y][x]] * pf
print(tot)
