import fileinput

def split_bc(bc, n):
    bc += '?' * len(bc)
    sbc = [list(bc[i:i + n]) for i in range(0, len(bc), n)]
    return sbc[0:-(-int(len(bc) / 2) // n)]

def min_inst(bc):
    for i in range(1, len(bc)):
        cols = [set(col) for col in zip(*split_bc(bc, i))]
        if all(len(s) == 1 or (len(s) == 2 and '?' in s) for s in cols):
            return i
    return len(bc)

tot = 0
for line in fileinput.input():
    tot += min_inst(line.strip())
print(tot)


    
    
