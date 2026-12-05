from itertools import product
from heapq import heappush, heappop


with open('data/day5.txt') as f:
    button_list = [b.strip('[]') for b in f.read().strip().split()]


def push(button: str, value: str) -> str:
    if '*' in button:
        return str(int(value) * int(button[1:]))
    elif '/' in button:
        return str(int(value) // int(button[1:]))
    elif '->' in button:
        return value.replace(*button.split('->'))
    elif button == 'oct':
        return f'{int(value):o}'
    elif button == 'bksp':
        return '0' if len(value) == 1 else value[0:-1]
    else:
        return button if value == '0' else value + button


def run(buttons: list[str]) -> int:
    value = '0'

    for button in buttons:
        value = push(button, value)

    return int(value)


def part1() -> None:
    print(sum({run(list(buttons))
          for buttons in product(button_list, repeat=3)}))


def part2() -> None:
    seen = {'0'}
    queue = [('0', button) for button in button_list]

    while queue:
        value, button = heappop(queue)

        value = push(button, value)
        if len(value) <= 4 and value not in seen:
            seen.add(value)
            for b in button_list:
                heappush(queue, (value, b))

    print(sum([int(v) for v in seen]))


if __name__ == '__main__':
    part1()
    part2()
