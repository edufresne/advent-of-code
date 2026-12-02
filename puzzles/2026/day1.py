from collections import defaultdict

from utils import puzzle


@puzzle
def part1(puzzle_input: list[str]):
    puzzle_input = [int(id_) for id_ in puzzle_input]
    occurrence_map = defaultdict(int)
    for item in puzzle_input:
        occurrence_map[item] += 1

    top_3 = sorted([(k, v) for k, v in occurrence_map.items()], key=lambda x: x[1], reverse=True)[:3]
    result = 1
    for item in top_3:
        result *= item[0]
    print(result)


@puzzle
def part2(puzzle_input: list[str]):
    puzzle_input = [int(id_) for id_ in puzzle_input]
    occurrence_map = defaultdict(int)
    for item in puzzle_input:
        occurrence_map[item] += 1

    top_3 = sorted([(k, v) for k, v in occurrence_map.items()], key=lambda x: x[1])[:3]
    result = 1
    for item in top_3:
        result *= item[0]
    print(result)



if __name__ == '__main__':
    part2()