import fileinput
from itertools import count

with fileinput.input() as lines:
    seed = next(lines).split()[1]
    start = int(next(lines).split()[2]) - 1
    mx = int(next(lines).split()[2])
ln = len(seed)
for i, j in zip(count(0), count(1, 2)):
    seed += seed[i:j][::-1]
    ln += (j - i)
    if ln > start + mx:
        break
print(seed[start:start + mx])


