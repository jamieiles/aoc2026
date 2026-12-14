from collections import defaultdict
from pathlib import Path
from itertools import pairwise
from heapq import heappush, heappop
from functools import reduce
import operator
from .utils import Grid, Point, all_directions


with open(Path('data/day10.txt')) as f:
    lines = [line.rstrip('\n') for line in f.readlines()]
    splits = [-1] + [idx for idx,
                     line in enumerate(lines) if not line] + [len(lines)]
    rooms = [lines[a+1:b] for a, b in pairwise(splits)]
    grids = [Grid(rows=r) for r in rooms]


def part1() -> None:
    def solve_room(grid: Grid) -> int:
        starts = grid.findall('@')
        ends = grid.findall('S')
        steps = 0

        for start, end in zip(starts, ends):
            queue = [(0, start)]
            visited = set([start])

            while queue:
                distance, pos = heappop(queue)
                if pos == end:
                    steps += distance
                    break

                for d in all_directions:
                    if pos + d in visited or grid[pos + d] == '#':
                        continue
                    visited.add(pos + d)
                    heappush(queue, (distance + 1, pos + d))

        return steps

    print(reduce(operator.mul, [solve_room(r) for r in grids]))


def part2() -> None:
    def room_weights(grid: Grid) -> dict[Point, int]:
        starts = grid.findall('@')
        ends = grid.findall('S')
        weights = {}

        for start, end in zip(starts, ends):
            queue = [(0, start)]
            visited = set([start])

            while queue:
                distance, pos = heappop(queue)
                weights[pos] = distance
                if pos == end:
                    for k in visited:
                        if k in weights:
                            weights[k] = distance - weights[k]
                    break

                for d in all_directions:
                    if pos + d in visited or grid[pos + d] == '#':
                        continue
                    visited.add(pos + d)
                    heappush(queue, (distance + 1, pos + d))

        return weights

    def solve_room(grid: Grid) -> int:
        weights = room_weights(grid)
        starts = tuple(grid.findall('@'))
        ends = tuple(grid.findall('S'))
        g_score = defaultdict(lambda: 1000000000)
        g_score[starts] = 0
        f_score = defaultdict(lambda: 1000000000)
        f_score[starts] = max([weights[s] for s in starts])

        open_set = [(f_score[starts], starts)]
        in_open_set = set((starts,))
        while open_set:
            score, poslist = heappop(open_set)
            if poslist == ends:
                return score
            in_open_set.remove(poslist)

            for d in all_directions:
                nextpos = tuple([pos + d if grid[pos + d] !=
                                '#' else pos for pos in poslist])
                if nextpos == poslist:
                    continue
                score = g_score[poslist] + 1
                if score < g_score[nextpos]:
                    g_score[nextpos] = score
                    f_score[nextpos] = score + \
                        max([weights.get(p, 0) for p in nextpos])
                    if nextpos not in in_open_set:
                        heappush(open_set, (f_score[nextpos], nextpos))
                        in_open_set.add(nextpos)
        raise ValueError('no solution')

    print(reduce(operator.mul, [solve_room(r) for r in grids]))


if __name__ == '__main__':
    part1()
    part2()
