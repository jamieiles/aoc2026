from collections import defaultdict
from .utils import Grid, Point

with open('data/day6.txt') as f:
    lights = defaultdict(list)
    for line in f.readlines():
        light, connections = line.strip().split('-')
        lights[light].extend(connections.split(','))
        for c in connections.split(','):
            lights[c].append(light)


def make_grid() -> Grid:
    def find_light(num_connections: int,
                   required_connections: list[str] = [],
                   connected: set[str] = set()) -> str | None:
        candidates = [l for l in lights if len(
            lights[l]) == num_connections and l not in connected]
        candidates = list(filter(lambda c: all(
            [n in lights[c] for n in required_connections]), candidates))
        if candidates:
            connected.add(candidates[0])
        return None if not candidates else candidates[0]

    connected = set()
    row = [find_light(2, connected=connected)]
    while light := find_light(3, [row[-1]], connected=connected):
        row.append(light)
    row.append(find_light(2, [row[-1]], connected=connected))
    grid = [row]

    num_rows = len(lights) // len(grid[0])
    while len(connected) != len(lights):
        row_num = len(grid)
        row = [find_light(2 if row_num == num_rows - 1 else 3,
                          [grid[row_num-1][0]], connected=connected)]
        while light := find_light(3 if row_num == num_rows - 1 else 4,
                                  [row[-1], grid[row_num-1][len(row)]],
                                  connected=connected):
            row.append(light)
        row.append(find_light(2 if row_num == num_rows - 1 else 3,
                   [row[-1], grid[row_num-1][len(row)]], connected=connected))
        grid.append(row)

    return Grid(rows=grid)


def part1(grid: Grid) -> None:
    print(grid[Point(grid.num_rows // 2, grid.num_cols // 2)])


def part2(grid: Grid) -> None:
    ref_points = [
        Point(47, 30),
        Point(29, 59),
        Point(56, 35)
    ]

    def aligned(grid) -> bool:
        p1 = grid.find('1')
        try:
            if grid[p1 + (ref_points[1] - ref_points[0])] != '2':
                return False
            if grid[p1 + (ref_points[2] - ref_points[0])] != '3':
                return False
        except IndexError:
            return False

        return True

    def align(grid: Grid) -> Grid:
        for i in range(8):
            grid = grid.rotate()
            if aligned(grid):
                return grid
            if i == 3:
                grid = grid.flip()
                if aligned(grid):
                    return grid

        raise KeyError('unable to align')

    grid = align(grid)
    print(grid.find('2026') + ref_points[0] - grid.find('1'))


if __name__ == '__main__':
    grid = make_grid()
    part1(grid)
    part2(grid)
