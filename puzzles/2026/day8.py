import math

import pylab as p

from utils import puzzle


@puzzle
def part1(puzzle_input: list[str]):
    seed = puzzle_input[0].split()[1]
    start = int(puzzle_input[1].split()[-1])
    length = int(puzzle_input[2].split()[-1])

    p = seed
    substring_size = 1
    i = 0
    while len(p) < (start + length):
        p += p[i:i+substring_size][::-1]
        i += 1
        substring_size += 1
    print(p[start-1:start+length-1])

    return p


@puzzle
def part2(puzzle_input: list[str]):
    seed = puzzle_input[0].split()[1]
    start = int(puzzle_input[1].split()[-1]) + 100000000000000
    length = int(puzzle_input[2].split()[-1])

    p2 = ""
    for i in range(length - 1, -1, -1):
        index_needed = start + i - 1
        while index_needed >= len(seed):
            step, n = iteration_params(seed=seed, start=index_needed - 1, length=1)
            index_to = step + (n - index_needed - 2)
            index_needed = index_to
        p2 += seed[index_needed]
    p2 = p2[::-1]
    print(p2)


def iteration_params(seed: str, start: int, length: int) -> tuple[int, int]:
    seed_length = len(seed)
    a, b, c = 1, 1, -2 * (length + start - seed_length)
    n1 = (-b + math.isqrt(b ** 2 - 4 * a * c)) // (2 * a)
    n2 = (-b - math.isqrt(b ** 2 - 4 * a * c)) // (2 * a)

    n = max(n1, n2) + 1
    return n, seed_length + (n * (n + 1)) // 2


if __name__ == '__main__':
    part2()