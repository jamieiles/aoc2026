from collections import defaultdict

with open('data/day1.txt') as f:
    ids = [int(i.strip()) for i in f.readlines()]


def part(reverse: bool) -> None:
    counts = defaultdict(int)
    for i in ids:
        counts[i] += 1
    sorted_ids = sorted(counts.keys(), reverse=reverse,
                        key=lambda a: counts[a])
    print(sorted_ids[0] * sorted_ids[1] * sorted_ids[2])


if __name__ == '__main__':
    part(True)
    part(False)
