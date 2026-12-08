import fileinput
import re
from itertools import product, chain

def bksp(s):
    return s[:-1] if len(s) > 1 else '0'

def octl(s):
    return oct(int(s))[2:]

def mk_mul(a):
    def mul(s):
        return str(int(s) * int(a))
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
        return a if s == '0' else s + a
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
#    print(d)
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
nums.add(0)
for p in chain.from_iterable(product(funcs, repeat=r) for r in range(1, 10)):
    val = '0'
    for f in p:
        val = f(val)
    nums.add(int(val))
tot = 0
for n in nums:
    tot += n
print(tot)
