import fileinput
from enum import Enum, auto
from typing import NamedTuple

class Id(Enum):
    OFF = auto()
    AT = auto()
    BET = auto()

class At(NamedTuple):
    id: Id
    x: int
    y: int


class Off(NamedTuple):
    id: Id
    dx: int
    dy: int
    src: str

class Bet(NamedTuple):
    id: Id
    a: str
    b: str

def parse(line):
    match line.split():
        case [name, "is", "at", xy]:
            x, y = map(int, xy.split(","))
            return name, At(Id.AT, x, y)
        case [name, "is", "between", a, "and", b]:
            return name, Bet(Id.BET, a, b)
        case [name, "is", offset, "from", src]:
            dx, dy = map(int, offset.split(","))
            return name, Off(Id.OFF, dx, dy, src)

def find(name, ops):
    op = ops[name]
    match op.id:
        case Id.OFF:
            x, y = find(op.src, ops)
            return (x + op.dx, y + op.dy)
        case Id.AT:
            return (op.x, op.y)
        case Id.BET:
            x1, y1 = find(op.a, ops)
            x2, y2 = find(op.b, ops)
            return int((x1 + x2) / 2), int((y1 + y2) / 2)

ops = {}
for line in fileinput.input():
    name, op = parse(line)
    ops[name] = op
x, y = find("SHOVEL", ops)
print(f'SHOVEL: {x} {y}')
