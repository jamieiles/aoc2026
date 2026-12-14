from math import inf


with open('data/day11.txt') as f:
    program = []
    for line in f.readlines():
        assert line.startswith('acc = ')
        if 'if' in line:
            operation, condition = line.replace(
                'acc = ', '').rstrip().split(' if ')
            program.append((operation, condition))
        else:
            operation = line.replace('acc = ', '').rstrip()
            program.append((operation, 'True'))


def part1() -> None:
    acc = 2026

    for operation, condition in program:
        if eval(condition, globals={'acc': acc}):
            acc = eval(operation, globals={'acc': acc})

    print(acc)


def merge_ranges(ranges) -> list[tuple[int, int]]:
    sorted_ranges = list(sorted(ranges))

    new_ranges = []
    for r in sorted_ranges:
        if new_ranges and r[0] <= new_ranges[-1][1] + 1:
            new_ranges[-1] = (new_ranges[-1][0], max(r[1], new_ranges[-1][1]))
        else:
            new_ranges.append(r)

    return new_ranges


def part2() -> None:
    ranges = [(2026, 2026)]

    def expand_ranges(instruction, ranges):
        operation, condition = instruction
        new_ranges = []

        for r in ranges:
            clamp_lo, clamp_hi = -inf, inf
            match operation.split():
                case 'acc', '+', val: in_lo, in_hi = (r[0]-int(val), r[1]-int(val))
                case val, '-', 'acc': in_lo, in_hi = (int(val)-r[1], int(val)-r[0])
                case _: raise ValueError('invalid instruction')

            comparator, comparison = (
                None, '0') if condition == 'True' else condition.split()[1:3]
            comparison = int(comparison)
            if comparator == '<':
                clamp_hi = comparison - 1
            elif comparator == '>':
                clamp_lo = comparison + 1

            if max(in_lo, clamp_lo) <= min(in_hi, clamp_hi):
                new_ranges.append((max(in_lo, clamp_lo), min(in_hi, clamp_hi)))
            if comparator == '<' and max(r[0], comparison) <= r[1]:
                new_ranges.append((max(r[0], comparison), r[1]))
            if comparator == '>' and min(r[1], comparison) >= r[0]:
                new_ranges.append((r[0], min(r[1], comparison)))

        return merge_ranges(new_ranges)

    for instruction in reversed(program):
        ranges = expand_ranges(instruction, ranges)
        assert ranges
    print(sum([x[-1] - x[0] + 1 for x in ranges]))


if __name__ == '__main__':
    part1()
    part2()
