import heapq
from collections import defaultdict
from itertools import combinations

from utils import puzzle
from utils.grid import Direction, shortest_path
from utils.typing import Position

# Steps to enter a room by one door, leave by the other and step into the next room.
Weights = dict[tuple[Direction, Direction], int]

# Where each door sits on a room drawn as a 2x2 square, so neighbouring rooms share a door position.
DOORS = {
    Direction.LEFT: (0, 1),
    Direction.RIGHT: (2, 1),
    Direction.UP: (1, 0),
    Direction.DOWN: (1, 2),
}
DOOR_PAIRS = list(combinations(DOORS, 2))


def parse(puzzle_input: list[str]) -> tuple[dict, dict]:
    puzzle_input = [l for l in puzzle_input if l.strip()]
    room_name = None
    mundane = []
    recursive = []
    mundanes, recursives = {}, {}
    for line in puzzle_input:
        if line.startswith('Room'):
            if room_name is not None:
                mundanes[room_name] = mundane
                recursives[room_name] = recursive
            room_name = line[6]
            mundane = []
            recursive = []
        elif '#' in line or '.' in line:
            mundane.append(line)
        else:
            recursive.append(line)

    mundanes[room_name] = mundane
    recursives[room_name] = recursive

    return recursives, mundanes


def weights_for_mundane(mundane: list[str]) -> Weights:
    last = len(mundane) - 1
    doors = {d: (x * last // 2, y * last // 2) for d, (x, y) in DOORS.items()}
    results = {}
    for start, end in DOOR_PAIRS:
        steps = shortest_path(mundane, doors[start], doors[end])
        if steps != float('inf'):
            results[(start, end)] = steps + 1
    return results


def distances(graph: dict[Position, list], start: Position) -> dict[Position, int]:
    min_heap = [(0, start)]
    dists = {start: 0}
    while min_heap:
        d, node = heapq.heappop(min_heap)
        if d > dists[node]:
            continue
        for neighbour, weight in graph[node]:
            if d + weight < dists.get(neighbour, float('inf')):
                dists[neighbour] = d + weight
                heapq.heappush(min_heap, (d + weight, neighbour))
    return dists


def weights_for_recursive(recursive: list[str], weights: dict[str, Weights]) -> Weights:
    graph = defaultdict(list)
    for y, row in enumerate(recursive):
        for x, room in enumerate(row):
            doors = {d: (2 * x + dx, 2 * y + dy) for d, (dx, dy) in DOORS.items()}
            for (start, end), weight in weights[room].items():
                graph[doors[start]].append((doors[end], weight))
                graph[doors[end]].append((doors[start], weight))

    # shortcut: only uses each side's middle door, wrong if an input lets off-centre doors connect to others
    size = len(recursive)
    doors = {d: (x * size, y * size) for d, (x, y) in DOORS.items()}
    dists = {d: distances(graph, door) for d, door in doors.items()}
    return {
        (start, end): dists[start][doors[end]]
        for start, end in DOOR_PAIRS
        if doors[end] in dists[start]
    }


def solve(puzzle_input: list[str], expansions: int) -> int:
    recursives, mundanes = parse(puzzle_input)
    weights = {k: weights_for_mundane(v) for k, v in mundanes.items()}
    # One extra round because the starting map is already room T's recursive diagram.
    for _ in range(expansions + 1):
        weights = {k: weights_for_recursive(v, weights) for k, v in recursives.items()}
    # The last step would leave the workshop, so don't count it.
    return weights['T'][(Direction.LEFT, Direction.RIGHT)] - 1


@puzzle
def part1(puzzle_input: list[str]):
    print(solve(puzzle_input, expansions=8))


if __name__ == '__main__':
    example = """
Room "T":
92tt9
2929t
TTt2T
ttt29
99t9t
##.##
##..#
..#..
#...#
##.##
Room "t":
t9tt9
9t2tt
t9t9t
tt22t
9tt29
##.##
##..#
..#..
#..##
##.##
Room "9":
92229
ttt9t
t2ttt
t9t29
9tt9t
##.##
###.#
..#..
#.###
##.##
Room "2":
92299
222t2
222t2
9t222
29229
##.##
#..##
..#..
##..#
##.##
""".splitlines()
    assert solve(example, expansions=0) == 40
    assert solve(example, expansions=8) == 19472200
    part1()
