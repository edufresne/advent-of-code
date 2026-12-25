import heapq
import math
from collections import deque, defaultdict

from utils import puzzle, xycoords


def shortest_distance(
    g: dict[tuple[int, int], set[tuple[int, int]]],
    start: tuple[int, int],
    end: tuple[int, int],
) -> int:
    distances = {k: float("inf") for k in g}
    distances[start] = 0

    priority_queue = [(0, start)]
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        if current_distance > distances[current_node]:
            continue

        for neighbor in g[current_node]:
            distance = current_distance + 1
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    print(f"Found distance from robot: {start} to {end}: {distances[end]}")
    return int(distances[end])


def solve_robot(region: list[str], robot: tuple[int, int]) -> int:
    q = deque([robot])
    shelter = None
    visited = set()
    distances = {robot: 0}
    for y, line in enumerate(region):
        for x, val in enumerate(line):
            if val != "#":
                distances[(x, y)] = 0

    graph = defaultdict(set)
    graph[robot] = set()
    while q:
        parent = q.popleft()
        adj = xycoords(region, parent)
        for pos in adj:
            if region[pos[1]][pos[0]] == "." and pos not in visited:
                graph[parent].add(pos)
                graph[pos].add(parent)
                q.append(pos)
            elif region[pos[1]][pos[0]] == "S":
                graph[parent].add(pos)
                graph[pos].add(parent)
                shelter = pos
        visited.add(parent)

    return shortest_distance(graph, robot, shelter)


def solve_region(region: list[str]) -> int:
    robots = []
    for y, line in enumerate(region):
        for x, val in enumerate(line):
            if val == "@":
                robots.append((x, y))

    val = sum(solve_robot(region, robot) for robot in robots)
    print(f"Region found total: {val}")
    return val


def parse_regions(puzzle_input: list[str]) -> list[list[str]]:
    return [r.splitlines() for r in "\n".join(puzzle_input).strip().split("\n\n")]


def solve_broadcast(region: list[str]) -> int:
    """A* where a node is the tuple of every robot's position.

    The group needs at least as many instructions as its farthest robot needs alone,
    so that distance is the heuristic.
    """
    cells = {
        (x, y): val
        for y, line in enumerate(region)
        for x, val in enumerate(line)
        if val != "#"
    }
    # Each robot is walled off from the others, so they can never collide.
    moves = [
        {
            (x, y): (x + dx, y + dy) if (x + dx, y + dy) in cells else (x, y)
            for x, y in cells
        }
        for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]
    ]

    to_shelter = {pos: 0 for pos, val in cells.items() if val == "S"}
    q = deque(to_shelter)
    while q:
        pos = q.popleft()
        for move in moves:
            if move[pos] not in to_shelter:
                to_shelter[move[pos]] = to_shelter[pos] + 1
                q.append(move[pos])

    start = tuple(pos for pos, val in cells.items() if val == "@")
    best = {start: 0}
    # Negated steps break ties in favour of the state that is furthest along.
    heap = [(max(to_shelter[pos] for pos in start), 0, start)]
    while heap:
        estimate, neg_steps, state = heapq.heappop(heap)
        steps = -neg_steps
        if steps > best[state]:
            continue
        if estimate == steps:
            print(f"Region found broadcast total: {steps}")
            return steps
        for move in moves:
            new_state = tuple([move[pos] for pos in state])
            if steps + 1 < best.get(new_state, math.inf):
                best[new_state] = steps + 1
                remaining = max([to_shelter[pos] for pos in new_state])
                heapq.heappush(heap, (steps + 1 + remaining, -steps - 1, new_state))
    raise ValueError("No broadcast sequence shelters every robot")


@puzzle
def part1(puzzle_input: list[str]):
    print(math.prod(solve_region(region) for region in parse_regions(puzzle_input)))


@puzzle
def part2(puzzle_input: list[str]):
    print(math.prod(solve_broadcast(region) for region in parse_regions(puzzle_input)))


EXAMPLE = """\
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""


if __name__ == "__main__":
    example = parse_regions(EXAMPLE.splitlines())
    assert [solve_broadcast(region) for region in example] == [21, 16, 34]
    part1()
    part2()
