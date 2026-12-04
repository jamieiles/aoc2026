with open('data/day4.txt') as f:
    barcodes = [i.strip() for i in f.readlines()]


def solve(barcode: str) -> int:
    def all_compatible(candidates: list[list[str]]) -> bool:
        for chars in zip(*candidates):
            if len(set([c for c in chars if c != '?'])) > 1:
                return False

        return True

    for i in range(1, len(barcode)):
        candidates = [
            list(barcode[j:j+i].ljust(i, '?')) for j in range(0, len(barcode), i)  # noqa
        ]
        if all_compatible(candidates):
            return i

    return len(barcode)


def shortest_repeat(barcode: str) -> str:
    def match(left: str, right: str) -> bool:
        for a, b in zip(left, right):
            if not (a == b or a == '?' or b == '?'):
                return False
        return True

    def repeated(candidate: str) -> bool:
        for i in range(0, len(barcode), len(candidate)):
            if not match(barcode[i:i+len(candidate)], candidate):
                return False
        return True

    for i in range(1, len(barcode)):
        if repeated(barcode[0:i]):
            return barcode[0:i]

    return barcode


def part1() -> None:
    print(sum([solve(b) for b in barcodes]))


def part2() -> None:
    print(len(shortest_repeat(''.join(barcodes))))


if __name__ == '__main__':
    part1()
    part2()
