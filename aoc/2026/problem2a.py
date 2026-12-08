import fileinput

with fileinput.input() as lines:
    prg = next(lines, '').strip()
wps = 'roygbv'
pos = 0
tot = 0
for w in prg:
    cnt = 1
    pos = (pos + 1) % 6
    while w != wps[pos]:
        cnt += 1
        pos = (pos + 1) % 6
    tot += cnt
print(tot)


