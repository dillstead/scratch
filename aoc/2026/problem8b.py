import fileinput
from itertools import count
import numpy as np
from pathlib import Path

with fileinput.input() as lines:
    seed = next(lines).split()[1]
    start = int(next(lines).split()[2]) + 100000000000000
    mx = int(next(lines).split()[2]) + start
sln = len(seed)
if Path("ranges.npy").is_file():
    rngs = np.load('ranges.npy', mmap_mode='r')
else:
    ln = sln
    for i, j in zip(count(1), count(1, 2)):
        ln += j - i + 1
        if ln > mx:
            break
    rngs = np.empty((4, i), dtype=np.int64)
    ln = sln
    for i, j in zip(count(1), count(1, 2)):
        ln += j - i + 1
        rngs[0, i - 1] = ln - (i - 1)
        rngs[1, i - 1] = ln
        rngs[2, i - 1] = i
        rngs[3, i - 1] = j
        if ln > mx:
            break
    np.save('ranges.npy', rngs)
for tar in range(start, mx):
    while tar > sln:
        i = np.searchsorted(rngs[0], tar, side='right') - 1
        tar = rngs[3, i] - (tar - rngs[0, i])
    print(f'{seed[tar - 1]}', end='')
print()
