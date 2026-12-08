from collections import defaultdict
from enum import Enum, auto

from utils import puzzle


class Side(Enum):
    TOP = auto()
    BOTTOM = auto()
    LEFT = auto()
    RIGHT = auto()

    def rotate(self):
        if self == Side.TOP:
            return Side.RIGHT
        elif self == Side.RIGHT:
            return Side.BOTTOM
        elif self == Side.BOTTOM:
            return Side.LEFT
        else:
            return Side.TOP

    def clockwise(self, p: tuple[int, int]) -> tuple[int, int]:
        if self == Side.TOP:
            return p[0] + 1, p[1]
        elif self == Side.RIGHT:
            return p[0], p[1] - 1
        elif self == Side.BOTTOM:
            return p[0] - 1, p[1]
        else:
            return p[0], p[1] + 1

    def inside(self, p: tuple[int, int]) -> tuple[int, int]:
        if self == Side.TOP:
            return p[0], p[1] - 1
        elif self == Side.RIGHT:
            return p[0] - 1, p[1]
        elif self == Side.BOTTOM:
            return p[0], p[1] + 1
        else:
            return p[0] + 1, p[1]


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
        adj_list = {
            k: {edge for edge in v if edge not in outside}
            for k, v in adj_list.items()
            if k not in outside
        }
        if len(adj_list) == 1:
            print(list(adj_list.keys())[0])
            return


@puzzle
def part2(puzzle_input: list[str]):
    coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    target = 2026
    sides = {}
    adj_list = defaultdict(set)
    for line in puzzle_input:
        left, right = line.split("-")
        connections = {int(val) for val in right.split(",")}
        key = int(left)
        adj_list[key].update(connections)
        for connection in connections:
            adj_list[connection].add(key)

    # Trim padding
    while adj_list:
        outside = {k for k in adj_list if len(adj_list[k]) < 4}
        if any(item in coords for item in outside):
            break
        adj_list = {
            k: {edge for edge in v if edge not in outside}
            for k, v in adj_list.items()
            if k not in outside
        }

    adj_list = {k: list(v) for k, v in adj_list.items()}
    edges = {k: v for k, v in adj_list.items() if len(v) < 4}
    src_id = 1
    dst_id = 3
    found = False
    for orientation in list(Side):
        for i in range(0, 2):
            sides[src_id] = orientation
            src_id_inside = next(
                item for item in adj_list[src_id] if len(adj_list[item]) > 3
            )
            sides[src_id_inside] = orientation
            coords[src_id_inside] = orientation.inside(coords[src_id])
            next_vals = [item for item in adj_list[src_id] if len(adj_list[item]) <= 3]
            last = next_vals[i]
            last_id_inside = next(
                item for item in adj_list[last] if len(adj_list[item]) > 3
            )
            sides[last_id_inside] = orientation
            coords[last] = orientation.clockwise(coords[src_id])
            coords[last_id_inside] = orientation.inside(coords[last])
            sides[last] = orientation
            visited = {src_id, last}
            while True:
                next_val = next(
                    (
                        val
                        for val in adj_list[last]
                        if val in edges and val not in visited
                    ),
                    None,
                )
                if next_val is None:
                    break
                position = orientation.clockwise(coords[last])
                if next_val == dst_id:
                    if position == coords[dst_id]:
                        print("Found orientation")
                        found = True
                    else:
                        print("Wrong orientation")
                        break
                coords[next_val] = position
                visited.add(next_val)
                last = next_val
                if len(adj_list[last]) == 2:
                    orientation = orientation.rotate()
                else:
                    inside = next(
                        item for item in adj_list[last] if len(adj_list[item]) == 4
                    )
                    sides[inside] = orientation
                    coords[inside] = orientation.inside(coords[last])
            if found:
                break
        if found:
            break

    while target not in coords:
        outside = {k for k in adj_list if len(adj_list[k]) < 4}
        adj_list = {
            k: {edge for edge in v if edge not in outside}
            for k, v in adj_list.items()
            if k not in outside
        }
        faces = {k for k in adj_list if len(adj_list[k]) == 3}
        for k in faces:
            inside_val = next(item for item in adj_list[k] if len(adj_list[item]) > 3)
            sides[inside_val] = sides[k]
            coords[inside_val] = sides[k].inside(coords[k])

    print(coords[target])


if __name__ == "__main__":
    part2()
