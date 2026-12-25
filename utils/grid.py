import heapq
from enum import Enum, auto

from utils.typing import Position


class Direction(Enum):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()


def xycoords(grid: list[str], pos: tuple[int, int]) -> list[tuple[int, int]]:
    n_rows = len(grid)
    n_cols = len(grid[0])
    results = []
    if pos[0] > 0:
        results.append((pos[0] - 1, pos[1]))
    if pos[0] < n_cols - 1:
        results.append((pos[0] + 1, pos[1]))
    if pos[1] > 0:
        results.append((pos[0], pos[1] - 1))
    if pos[1] < n_rows - 1:
        results.append((pos[0], pos[1] + 1))

    return results


def shortest_path(m: list[str], start: Position, end: Position) -> int:
    min_heap = [(0, start)]
    dists = {start: 0}
    while min_heap:
        d, node = heapq.heappop(min_heap)
        if d > dists[node]:
            continue

        for neighbour in xycoords(m, node):
            if m[neighbour[1]][neighbour[0]] == '#':
                continue
            if d + 1 < dists.get(neighbour, float('inf')):
                dists[neighbour] = d + 1
                heapq.heappush(min_heap, (dists[neighbour], neighbour))

    return dists.get(end, float('inf'))
