with open('data/day2.txt') as f:
    program = f.read().rstrip()
    waypoints = 'roygbv'


def part1() -> None:
    pos = 0

    for target in program:
        offset = pos % len(waypoints)
        dest_offset = waypoints.find(target)

        if dest_offset > offset:
            pos += dest_offset - offset
        else:
            pos += len(waypoints) - offset + dest_offset

    print(pos)


def part2() -> None:
    pos = 0
    instruction_counts = {instr: program.count(instr) for instr in waypoints}

    while sum(instruction_counts.values()) != 0:
        for i in range(6, 0, -1):
            offset = pos % len(waypoints)
            target = waypoints[(offset + i) % len(waypoints)]
            if instruction_counts[target]:
                pos += instruction_counts[target] * i
                instruction_counts[target] = 0
                break

    print(pos)


if __name__ == '__main__':
    part1()
    part2()
