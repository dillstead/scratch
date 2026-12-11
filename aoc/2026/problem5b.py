import fileinput
import re
from itertools import product, chain

def bksp(s):
    return s[:-1] if len(s) > 1 else '0'

def octl(s):
    up = oct(int(s))[2:]
    return up if len(up) < 5 else s

def mk_mul(a):
    def mul(s):
        up = str(int(s) * int(a))
        return up if len(up) < 5 else s
    return mul

def mk_div(a):
    def div(s):
        return str(int(s) // int(a))
    return div

def mk_repl(a, b):
    def repl(s):
        return s.replace(a, b)
    return repl

def mk_app(a):
    def app(s):
        up = a if s == '0' else s + a
        return up if len(up) < 5 else s
    return app
    
TOKEN = re.compile(r'\[(?:(?P<bksp>bksp)'
                   '|(?P<oct>oct)'
                   '|\*(?P<mul>\d)'
                   '|/(?P<div>\d)'
                   '|(?P<a>\d)->(?P<b>\d)'
                   '|(?P<app>\d))\]')

with fileinput.input() as lines:
    btns = next(lines, '').strip()
funcs = []
for btn in btns.split():
    d = TOKEN.fullmatch(btn).groupdict()
    if d['bksp']:
        funcs.append(bksp)
    elif d['oct']:
        funcs.append(octl)
    elif d['mul']:
        funcs.append(mk_mul(d['mul']))
    elif d['div']:
        funcs.append(mk_div(d['div']))
    elif d['app']:
        funcs.append(mk_app(d['app']))
    else:
        funcs.append(mk_repl(d['a'], d['b']))

nums = set()
start = { '0' }
end = set()
cnt = 0
while True:
    for s in start:
        for p in chain.from_iterable(product(funcs, repeat=r) for r in range(1, 4)):            
            val = s
            for f in p:
                val = f(val)
            end.add(val)
    ns = len(nums)
    nums.update(end)
    if ns == len(nums):
        break;
    t = start
    start = end
    end = t
    end.clear()
tot = 0
for n in nums:
    tot += int(n)
print(tot)
