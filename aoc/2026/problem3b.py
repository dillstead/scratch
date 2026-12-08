import itertools
import fileinput

# remove set, store grid
pts = []
pt = set()
y = 0
for line in fileinput.input():
    for x, c in enumerate(line.strip()):
        if c == '#':
            pts.append((y, x))
            pt.add((y, x))
    y += 1
tot = 0
for p in list(itertools.combinations(pts, 2)):
    y0, x0 = p[0]
    y1, x1 = p[1]
    if x0 < x1:
        if (y0 + (x1 - x0), x0 - (y1 - y0)) in pt \
           and (y1 + (x1 - x0), x1 - (y1 - y0)) in pt:
            tot += 1
    else:
        if (y0 + (x0 - x1), x0 + (y1 - y0)) in pt \
           and (y1 + (x0 - x1), x1 + (y1 - y0)) in pt:
            tot += 1
print(int(tot / 2))

