from pathlib import Path
from itertools import combinations
from .utils import Grid, Point

grid = Grid(filename=Path('data/day3.txt'))


def part1() -> None:
    squares = 0
    # Iterate pairs of trees in a row, check if the other corners appear in
    # later rows
    for rownum, row in enumerate(grid.rows):
        tree_cols = [col for col, cell in enumerate(row) if cell == '#']

        for a, b in combinations(tree_cols, 2):
            width = abs(a - b)
            c = Point(rownum + width, a)
            d = Point(rownum + width, b)
            if c in grid and d in grid and grid[c] == grid[d] == '#':
                squares += 1
    print(squares)


def part2() -> None:
    squares = 0
    trees = list(grid.findall('#'))
    tree_set = set(trees)

    for a, b in combinations(trees, 2):
        delta = b - a
        if delta.col > 0:
            continue
        c = a + Point(delta.col, -delta.row)
        d = c + delta

        if c in tree_set and d in tree_set:
            squares += 1

    print(squares)


if __name__ == '__main__':
    part1()
    part2()
