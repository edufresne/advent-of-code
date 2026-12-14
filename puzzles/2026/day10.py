import heapq
import itertools
import math
from collections import deque, defaultdict

from utils import puzzle, xycoords


def shortest_distance(g: dict[tuple[int, int], set[tuple[int, int]]], start: tuple[int, int], end: tuple[int, int]) -> int:
    distances = {k: float('inf') for k in g}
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

    print(f'Found distance from robot: {start} to {end}: {distances[end]}')
    return int(distances[end])


def solve_robot(region: list[str], robot: tuple[int, int]) -> int:
    q = deque([robot])
    shelter = None
    visited = set()
    distances = {robot: 0}
    for y, line in enumerate(region):
        for x, val in enumerate(line):
            if val != '#':
                distances[(x, y)] = 0

    graph = defaultdict(set)
    graph[robot] = set()
    while q:
        parent = q.popleft()
        adj = xycoords(region, parent)
        for pos in adj:
            if region[pos[1]][pos[0]] == '.' and pos not in visited:
                graph[parent].add(pos)
                graph[pos].add(parent)
                q.append(pos)
            elif region[pos[1]][pos[0]] == 'S':
                graph[parent].add(pos)
                graph[pos].add(parent)
                shelter = pos
        visited.add(parent)

    return shortest_distance(graph, robot, shelter)


def solve_region(region: list[str]) -> int:
    robots = []
    for y, line in enumerate(region):
        for x, val in enumerate(line):
            if val == '@':
                robots.append((x, y))

    val = sum(solve_robot(region, robot) for robot in robots)
    print(f'Region found total: {val}')
    return val

@puzzle
def part1(puzzle_input: list[str]):
    regions: list[list[str]] = []
    region = []
    for line in puzzle_input:
        region.append(line)
        if not line.strip():
            regions.append(region)
            region = []
    regions.append(region)

    print(math.prod([solve_region(region) for region in regions]))


if __name__ == '__main__':
    part1()