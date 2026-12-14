from pathlib import Path
from .utils import Grid, Point, all_directions, Direction


directions = {
    '|': (Direction.UP, Direction.DOWN),
    '-': (Direction.LEFT, Direction.RIGHT),
    'J': (Direction.UP, Direction.LEFT),
    'L': (Direction.UP, Direction.RIGHT),
    '7': (Direction.DOWN, Direction.LEFT),
    'F': (Direction.DOWN, Direction.RIGHT),
}


def dirs_to_tile(dirs: list[Point]) -> str:
    dirmap = {frozenset(v): k for k, v in directions.items()}

    return dirmap[frozenset(dirs)]


def part(part: int) -> None:
    grid = Grid(filename=Path('data/day9.txt'))

    def is_obstructed(pos: Point, direction: Point) -> bool:
        if pos + direction not in grid or grid[pos + direction] == '#':
            return True
        if grid[pos + direction] == '.':
            return False
        return direction * -1 not in directions[grid[pos + direction]]

    def is_connected(pos: Point, direction: Point) -> bool:
        if pos + direction not in grid or grid[pos + direction] in '#.':
            return False
        return direction * -1 in directions[grid[pos + direction]]

    obstructions = {
        pos: [d for d in all_directions if is_obstructed(pos, d)] for pos in grid
    }
    connections = {
        pos: [d for d in all_directions if is_connected(pos, d)] for pos in grid
    }

    def make_connection(pos: Point, directions: list[Point]) -> None:
        for d in directions:
            connections[pos + d].append(d * -1)
        for d in all_directions:
            if d in directions:
                continue
            if pos + d not in grid:
                continue
            if d * -1 not in obstructions[pos + d]:
                obstructions[pos + d].append(d * -1)
        grid[pos] = dirs_to_tile(directions)

    def follow(pos: Point, direction: Point) -> Point:
        prev = pos
        pos = pos + direction
        while grid[pos] != '.':
            for d in directions[grid[pos]]:
                if pos + d != prev:
                    prev = pos
                    pos += d
                    break
        return pos

    def fill():
        progress = True
        while progress:
            progress = False
            for pos in grid:
                if grid[pos] != '.':
                    continue
                if len(obstructions[pos]) == 2:
                    make_connection(
                        pos, [d for d in all_directions if d not in obstructions[pos]])
                    progress = True
                elif len(connections[pos]) == 2:
                    make_connection(
                        pos, [d for d in all_directions if d in connections[pos]])
                    progress = True
                elif part == 2 and len(connections[pos]) == 1 and len(obstructions[pos]) <= 1:
                    segment_end = follow(pos, connections[pos][0])
                    delta = segment_end - pos
                    if pos.manhattan(segment_end) == 1:
                        if delta not in obstructions[pos]:
                            obstructions[pos].append(delta)
                        if delta * -1 not in obstructions[segment_end]:
                            obstructions[segment_end].append(delta * -1)
                        progress = True

    def cost() -> int:
        total = 0
        for pos in grid:
            factor = 1 + pos.col * 1000 + pos.row
            match grid[pos]:
                case '|': total += 2 * factor
                case '-': total += 3 * factor
                case 'F': total += 5 * factor
                case '7': total += 7 * factor
                case 'L': total += 11 * factor
                case 'J': total += 13 * factor
                case _: pass
        return total

    fill()
    print(cost())


if __name__ == '__main__':
    part(1)
    part(2)
