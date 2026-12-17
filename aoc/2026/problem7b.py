import fileinput
from enum import Enum, auto
from typing import NamedTuple
from sympy import symbols, Eq, solve

class Id(Enum):
    OFF = auto()
    AT = auto()
    BET = auto()

class At(NamedTuple):
    id: Id
    name: str
    x: int
    y: int


class Off(NamedTuple):
    id: Id
    name: str
    dx: int
    dy: int
    src: str

class Bet(NamedTuple):
    id: Id
    name: str
    a: str
    b: str

def parse(line, ops, vs):
    match line.split():
        case [name, "is", "at", xy]:
            x, y = map(int, xy.split(","))
            ops.append(At(Id.AT, name, x, y))
            vs.setdefault(name, symbols(name))
        case [name, "is", "between", a, "and", b]:
            ops.append(Bet(Id.BET, name, a, b))
            vs.setdefault(name, symbols(name))
            vs.setdefault(a, symbols(a))
            vs.setdefault(b, symbols(b))
        case [name, "is", offset, "from", src]:
            dx, dy = map(int, offset.split(","))
            ops.append(Off(Id.OFF, name, dx, dy, src))
            vs.setdefault(name, symbols(name))
            vs.setdefault(src, symbols(src))

def term(t, vs):
    return vs[t] if isinstance(t, str) else t

def add_eq(eqs, left, right, vs):
    L = sum(c * term(t, vs) for c, t in left)
    R = sum(c * term(t, vs) for c, t in right)
    eqs.append(Eq(L, R))

ops = []
vs = {}
for line in fileinput.input():
    parse(line, ops, vs)
xeqs = []
yeqs = []
for op in ops:
    match op.id:
        case Id.OFF:
            add_eq(xeqs, [(1, op.name)], [(1, op.src), (1, op.dx)], vs)
            add_eq(yeqs, [(1, op.name)], [(1, op.src), (1, op.dy)], vs)
        case Id.AT:
            add_eq(xeqs, [(1, op.name)], [(1, op.x)], vs)
            add_eq(yeqs, [(1, op.name)], [(1, op.y)], vs)
        case Id.BET:
            add_eq(xeqs, [(2, op.name)], [(1, op.a), (1, op.b)], vs)
            add_eq(yeqs, [(2, op.name)], [(1, op.a), (1, op.b)], vs)
xres = solve(xeqs, list(vs.values()), dict=True)
yres = solve(yeqs, list(vs.values()), dict=True)
print(xres[0][vs['X']])
print(yres[0][vs['X']])
