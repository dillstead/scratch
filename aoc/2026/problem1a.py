import fileinput
import math
from collections import defaultdict

cnts = defaultdict(int)
for line in fileinput.input():
    sn = line.strip()
    cnt = cnts[sn]
    cnts[sn] = cnt + 1
com = sorted(cnts.items(), key=lambda item: item[1], reverse=True)[:3]
print(math.prod(int(pair[0]) for pair in com))


    

    
