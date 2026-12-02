import math
from collections import Counter

from utils import puzzle


S = "roygbv"


def build_distance_map():
    n = len(S)
    distances = {}
    for i, c1 in enumerate(S):
        for j, c2 in enumerate(S):
            if i == j:
                distances[(c1, c2)] = n
            elif j < i:
                distances[(c1, c2)] = n + (j - i)
            else:
                distances[(c1, c2)] = j - i
    return distances


DISTANCE_MAP = build_distance_map()


def solve_part1(program: str):
    program = 'r' + program
    distance = 0
    for i, c1 in enumerate(program):
        if i + 1 == len(program):
            break
        c2 = program[i + 1]
        distance += DISTANCE_MAP[(c1, c2)]

    print(distance)


@puzzle
def part1(puzzle_input: list[str]):
    """
    Simply stores the distances between each jump in a lookup map of tuples. Iterates once through
    and sums all of the distances. Runs in O(n + k^2) where k is the number of colors.
    """
    solve_part1(puzzle_input[0])



@puzzle
def part2(puzzle_input: list[str]):
    """
    Does part2 but the optimization is putting the same colors beside each other. You know the pre-defined
    best order is the original string but left bit shifted and reversed. One can simply count the occurrences in this
    order and rewrite the program as the count of each. Feed it back into part1 for same time complexity.
    """
    puzzle_input = puzzle_input[0]
    max_order = 'rvbgyo'
    counter = Counter(puzzle_input)
    s = ""
    for c in max_order:
        s += c * counter[c]
    print(s)
    solve_part1(s)


if __name__ == '__main__':
    part2()