from math import sqrt


with open('data/day8.txt') as f:
    param_dict = {
        x.split(':')[0].strip(): x.split(':')[1].strip() for x in f.readlines()
    }


def part1() -> None:
    buffer = param_dict['Seed']
    start = int(param_dict['Password start'])
    length = int(param_dict['Password length'])
    i = 0
    while len(buffer) < start + length:
        buffer += str(''.join(reversed(buffer[i:i + i + 1])))
        i += 1
    print(buffer[start - 1:start - 1 + length])


def part2() -> None:
    buffer = param_dict['Seed']
    seed_length = len(buffer)
    start = int(param_dict['Password start'])
    length = int(param_dict['Password length'])

    def pos_to_next(target: int) -> int:
        def tri_root(target: int) -> int:
            return int((sqrt((8 * (target - seed_length)) + 1) - 1) / 2) + 1

        generation = tri_root(target)
        buflen = seed_length + ((generation*(generation+1)//2))

        copy_start = (buflen - generation)
        offset = (generation - 1) - (target - copy_start)

        return generation - 1 + offset

    def backtrack(pos: int) -> str:
        # In generation N, the characters are N reversed from offset N,
        # So if we're within the seed, return the seed, otherwise it's
        # back a generation
        if pos < seed_length:
            return buffer[pos]

        return backtrack(pos_to_next(pos))

    print(''.join([backtrack(i) for i in range(100000000000000 + start - 1,
                   100000000000000 + start - 1 + length)]))


if __name__ == '__main__':
    part1()
    part2()
