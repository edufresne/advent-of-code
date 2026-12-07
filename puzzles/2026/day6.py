import math
from collections import defaultdict, deque
from copy import deepcopy
from dataclasses import dataclass
from enum import Enum, auto

from utils import puzzle


class Direction(Enum):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()


@dataclass
class Edge:
    src_id: int
    direction: Direction
    dest_id: int



@puzzle
def part1(puzzle_input: list[str]):
    adj_list = defaultdict(set)
    for line in puzzle_input:
        left, right = line.split("-")
        connections = {int(val) for val in right.split(",")}
        key = int(left)
        adj_list[key].update(connections)
        for connection in connections:
            adj_list[connection].add(key)

    while adj_list:
        outside = {k for k in adj_list if len(adj_list[k]) < 4}
        adj_list = {k: {edge for edge in v if edge not in outside} for k, v in adj_list.items() if k not in outside}
        if len(adj_list) == 1:
            print(list(adj_list.keys())[0])
            return


@puzzle
def part2(puzzle_input: list[str]):
    adj_list = defaultdict(set)
    for line in puzzle_input:
        left, right = line.split("-")
        connections = {int(val) for val in right.split(",")}
        key = int(left)
        adj_list[key].update(connections)
        for connection in connections:
            adj_list[connection].add(key)

    depth = 1
    positions = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    target = 2026
    new_list = deepcopy(adj_list)
    center = None
    while new_list:
        outside = {k for k in new_list if len(new_list[k]) < 4}
        corners = {k for k in outside if len(new_list[k]) == 2}
        new_list = {k: {edge for edge in v if edge not in outside} for k, v in new_list.items() if k not in outside}
        if len(new_list) == 1:
            center = list(new_list.keys())[0]
            break
        depth += 1

    print(center)
    q = deque({})




if __name__ == '__main__':
    part2()