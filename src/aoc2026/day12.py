from functools import cache
from .utils import Grid, Point, all_directions, Direction
from itertools import pairwise, permutations
from heapq import heappush, heappop
import re


def part1():
    rooms = {}

    def parse_room(room):
        room_id = re.search(r'Room \"([a-zA-Z0-9]+)\"', room[0]).groups()[0]
        recursive = Grid(lines=room[2:2+19])
        mundane = Grid(lines=room[22:22+19])
        rooms[room_id] = {
            'recursive': recursive,
            'mundane': mundane,
            'mundane_routes': {},
        }

    with open('data/day12.txt') as f:
        lines = [line.rstrip('\n') for line in f.readlines()]
        splits = [idx for idx,
                  line in enumerate(lines) if line.startswith('Room')] + [len(lines)]
        for room in [lines[a:b] for a, b in pairwise(splits)]:
            parse_room(room)

    def solve_mundane(room_name: str):
        grid = rooms[room_name]['mundane']
        doors = [
            Point(0, ((grid.num_cols - 1) // 2)),
            Point((grid.num_rows - 1), ((grid.num_cols - 1) // 2)),
            Point(((grid.num_rows - 1) // 2), 0),
            Point(((grid.num_rows - 1) // 2), (grid.num_cols - 1)),
        ]

        for start, end in permutations(doors, 2):
            queue = [(0, start)]
            assert grid[start] == '.'
            visited = set()

            while queue:
                distance, pos = heappop(queue)
                if pos == end:
                    rooms[room_name]['mundane_routes'][(start, end)] = distance
                    break
                for d in all_directions:
                    if pos + d in grid and grid[pos + d] == '.' and pos + d not in visited:
                        heappush(queue, (distance + 1, pos + d))
                        visited.add(pos + d)

    for r in rooms.keys():
        solve_mundane(r)

    @cache
    def solve_recursive(room_name: str, depth: int,
                        start_door: Point, end_door: Point) -> int:
        if depth == 9:
            return rooms[room_name]['mundane_routes'].get((start_door, end_door), None)

        grid = rooms[room_name]['recursive']
        queue = [(0, start_door, start_door)]
        visited = set()

        doors = {
            Direction.UP: Point(0, ((grid.num_cols - 1) // 2)),
            Direction.DOWN: Point((grid.num_rows - 1), ((grid.num_cols - 1) // 2)),
            Direction.LEFT: Point(((grid.num_rows - 1) // 2), 0),
            Direction.RIGHT: Point(((grid.num_rows - 1) // 2), (grid.num_cols - 1)),
        }

        while queue:
            distance, pos, door = heappop(queue)
            if pos == end_door and door == end_door:
                return distance

            for direction, exit_door in doors.items():
                if pos == end_door and exit_door == end_door:
                    heappush(
                        queue, (distance + solve_recursive(grid[pos], depth + 1,
                                                           door, exit_door),
                                pos, exit_door))
                elif (pos + direction in grid and door != exit_door and
                      (pos + direction, exit_door) not in visited):
                    next_distance = solve_recursive(
                        grid[pos], depth + 1, door, exit_door)
                    if next_distance:
                        entry_door = doors[direction * -1]
                        heappush(queue, (distance + next_distance +
                                 1, pos + direction, entry_door))
                        visited.add((pos + direction, exit_door))

    print(solve_recursive('T', 0, Point(9, 0), Point(9, 18)))


if __name__ == '__main__':
    part1()
