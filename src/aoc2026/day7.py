import numpy
import pandas
from dataclasses import dataclass
import re
from .utils import Point

locations = {}
constraints = []


@dataclass
class Relative:
    source: str
    delta: Point
    dest: str

    def __init__(self, dest: str, delta: Point, source: str):
        self.source = source
        self.delta = delta
        self.dest = dest

    def resolved(self) -> bool:
        return self.source in locations and self.dest in locations

    def resolve(self):
        if self.source in locations and self.dest not in locations:
            locations[self.dest] = locations[self.source] + self.delta


@dataclass
class Between:
    name: str
    between: list[str]

    def __init__(self, name: str, between: list[str]):
        self.name = name
        self.between = between

    def resolved(self) -> bool:
        return self.name in locations and \
            all([x in locations for x in self.between])

    def resolve(self):
        if self.between[0] in locations and self.between[1] in locations:
            delta = locations[self.between[1]] - locations[self.between[0]]
            locations[self.name] = locations[self.between[0]] + delta // 2


with open('data/day7.txt') as f:
    for line in f.readlines():
        if 'is at' in line:
            g = re.match(
                r'(?P<name>[A-Z]+) is at (?P<x>\d+),(?P<y>\d+)',
                line.strip()).groupdict()
            locations[g['name']] = Point(int(g['x']), int(g['y']))
        elif 'is between' in line:
            g = re.match(
                r'(?P<name>[A-Z]+) is between (?P<a>[A-Z]+) and (?P<b>[A-Z]+)',
                line.strip()).groupdict()
            constraints.append(Between(g['name'], [g['a'], g['b']]))
        elif 'from' in line:
            g = re.match(
                r'(?P<name>[A-Z]+) is (?P<x>[+-]\d+),(?P<y>[+-]\d+) from (?P<from>[A-Z]+)',  # noqa
                line.strip()).groupdict()
            constraints.append(Relative(
                g['name'], Point(int(g['x']), int(g['y'])), g['from']))


def part1() -> None:
    while 'SHOVEL' not in locations:
        for x in [x for x in constraints if not x.resolved()]:
            x.resolve()
    print(locations['SHOVEL'])


def part2() -> None:
    # The previous flood fill is not sufficient for complex constraints.
    # Consider:
    #
    # A...B...C...D...E
    # P1..............P2
    # B is between A and D
    # C is between B and E
    # D is between C and E
    # B is X from D
    # A is at P1
    # E is at P2
    #
    # This cannot be solved iteratively, instead we need to solve a series of
    # linear equations
    coeffs = []
    dependents = []
    for name, loc in locations.items():
        coeffs.append({name: 1})
        dependents.append(complex(loc.row, loc.col))
    for c in constraints:
        if isinstance(c, Between):
            coeffs.append(
                {c.name: 1, c.between[0]: -0.5, c.between[1]: -0.5})
            dependents.append(complex(0, 0))
        elif isinstance(c, Relative):
            coeffs.append(
                {c.source: -1, c.dest: 1})
            dependents.append(complex(c.delta.row, c.delta.col))

    df = pandas.DataFrame(coeffs).fillna(0)
    result = numpy.linalg.lstsq(df, dependents)[0].round()
    v = result[[*df].index('X')]
    print(int(v.real), int(v.imag))


if __name__ == '__main__':
    part1()
    part2()
