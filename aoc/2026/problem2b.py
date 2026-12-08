import fileinput
from collections import defaultdict

with fileinput.input() as lines:
    prg = next(lines, '').strip()
cnts = defaultdict(int)
for w in prg:
    cnt = cnts[w]
    cnts[w] = cnt + 1
for sw in 'rvbgyo':
    print(sw * cnts[sw], end='')
print()






