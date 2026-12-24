from collections import deque
from enum import StrEnum, auto, Enum
from typing import Self

from utils import puzzle, xycoords


class Direction(Enum):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()

    @property
    def opposite(self):
        match self:
            case Direction.UP:
                return Direction.DOWN
            case Direction.DOWN:
                return Direction.UP
            case Direction.LEFT:
                return Direction.RIGHT
            case Direction.RIGHT:
                return Direction.LEFT
        raise ValueError


class Piece(StrEnum):
    LEFT_TO_RIGHT = "-"
    BOTTOM_TO_TOP = "|"
    BOTTOM_TO_RIGHT = "F"
    BOTTOM_TO_LEFT = "7"
    TOP_TO_LEFT = "J"
    TOP_TO_RIGHT = "L"
    OBSTRUCTION = "#"
    EMPTY = "."

    def connects(self, piece: Self, direction: Direction) -> bool:
        d_map = {
            Direction.UP: (self.BOTTOM_TO_TOP, self.TOP_TO_LEFT, self.TOP_TO_RIGHT),
            Direction.DOWN: (
                self.BOTTOM_TO_TOP,
                self.BOTTOM_TO_LEFT,
                self.BOTTOM_TO_RIGHT,
            ),
            Direction.RIGHT: (
                self.LEFT_TO_RIGHT,
                self.BOTTOM_TO_RIGHT,
                self.TOP_TO_RIGHT,
            ),
            Direction.LEFT: (self.LEFT_TO_RIGHT, self.BOTTOM_TO_LEFT, self.TOP_TO_LEFT),
        }
        return self in d_map[direction] and piece in d_map[direction.opposite]


def possibilities(m: list[str], pos: tuple[int, int]) -> set[Piece]:
    possible = set({p for p in Piece if p not in (Piece.EMPTY, Piece.OBSTRUCTION)})
    val_left = "#" if pos[0] == 0 else m[pos[1]][pos[0] - 1]
    val_right = "#" if pos[0] == len(m[0]) - 1 else m[pos[1]][pos[0] + 1]
    val_up = "#" if pos[1] == 0 else m[pos[1] - 1][pos[0]]
    val_down = "#" if pos[1] == len(m) - 1 else m[pos[1] + 1][pos[0]]
    blocked_left = val_left in (
        Piece.TOP_TO_LEFT,
        Piece.BOTTOM_TO_LEFT,
        Piece.OBSTRUCTION,
        Piece.BOTTOM_TO_TOP,
    )
    blocked_right = val_right in (
        Piece.TOP_TO_RIGHT,
        Piece.BOTTOM_TO_RIGHT,
        Piece.OBSTRUCTION,
        Piece.BOTTOM_TO_TOP,
    )
    blocked_up = val_up in (
        Piece.TOP_TO_LEFT,
        Piece.TOP_TO_RIGHT,
        Piece.OBSTRUCTION,
        Piece.LEFT_TO_RIGHT,
    )
    blocked_down = val_down in (
        Piece.BOTTOM_TO_LEFT,
        Piece.BOTTOM_TO_RIGHT,
        Piece.OBSTRUCTION,
        Piece.LEFT_TO_RIGHT,
    )

    if blocked_left:
        possible.discard(Piece.TOP_TO_LEFT)
        possible.discard(Piece.BOTTOM_TO_LEFT)
        possible.discard(Piece.LEFT_TO_RIGHT)
    if blocked_right:
        possible.discard(Piece.TOP_TO_RIGHT)
        possible.discard(Piece.BOTTOM_TO_RIGHT)
        possible.discard(Piece.LEFT_TO_RIGHT)
    if blocked_up:
        possible.discard(Piece.TOP_TO_LEFT)
        possible.discard(Piece.TOP_TO_RIGHT)
        possible.discard(Piece.BOTTOM_TO_TOP)
    if blocked_down:
        possible.discard(Piece.BOTTOM_TO_LEFT)
        possible.discard(Piece.BOTTOM_TO_RIGHT)
        possible.discard(Piece.BOTTOM_TO_TOP)

    if val_left in (Piece.TOP_TO_RIGHT, Piece.BOTTOM_TO_RIGHT, Piece.LEFT_TO_RIGHT):
        possible.discard(Piece.BOTTOM_TO_TOP)
        possible.discard(Piece.TOP_TO_RIGHT)
        possible.discard(Piece.BOTTOM_TO_RIGHT)
    if val_right in (Piece.TOP_TO_LEFT, Piece.BOTTOM_TO_LEFT, Piece.LEFT_TO_RIGHT):
        possible.discard(Piece.BOTTOM_TO_TOP)
        possible.discard(Piece.BOTTOM_TO_LEFT)
        possible.discard(Piece.TOP_TO_LEFT)
    if val_up in (Piece.BOTTOM_TO_LEFT, Piece.BOTTOM_TO_RIGHT, Piece.BOTTOM_TO_TOP):
        possible.discard(Piece.BOTTOM_TO_LEFT)
        possible.discard(Piece.BOTTOM_TO_RIGHT)
        possible.discard(Piece.LEFT_TO_RIGHT)
    if val_down in (Piece.TOP_TO_LEFT, Piece.TOP_TO_RIGHT, Piece.BOTTOM_TO_TOP):
        possible.discard(Piece.TOP_TO_LEFT)
        possible.discard(Piece.TOP_TO_RIGHT)
        possible.discard(Piece.LEFT_TO_RIGHT)

    if len(possible) == 0:
        raise ValueError("Impossible scenario")

    return possible


def check(m: list[str], pos: tuple[int, int]) -> str | None:
    result = possibilities(m, pos)
    return result.pop() if len(result) == 1 else None


def time_to_print(puzzle_input: list[str]) -> int:
    total = 0
    for y, row in enumerate(puzzle_input):
        for x, val in enumerate(row):
            if val == Piece.BOTTOM_TO_TOP:
                r = 2
            elif val == Piece.LEFT_TO_RIGHT:
                r = 3
            elif val == Piece.BOTTOM_TO_RIGHT:
                r = 5
            elif val == Piece.BOTTOM_TO_LEFT:
                r = 7
            elif val == Piece.TOP_TO_RIGHT:
                r = 11
            elif val == Piece.TOP_TO_LEFT:
                r = 13
            else:
                continue
            total += r * (1 + y + (1000 * x))

    return total


@puzzle
def part1(puzzle_input: list[str]):
    q = deque()
    for y, row in enumerate(puzzle_input):
        for x, val in enumerate(puzzle_input[y]):
            if val == Piece.EMPTY:
                q.append((x, y))

    while q:
        pos = q.popleft()
        val = puzzle_input[pos[1]][pos[0]]
        if val != Piece.EMPTY:
            continue

        val = check(puzzle_input, pos)
        if val is not None:
            l = list(puzzle_input[pos[1]])
            l[pos[0]] = val
            puzzle_input[pos[1]] = "".join(l)
            adj = xycoords(puzzle_input, pos)
            q.extend(adj)

    for line in puzzle_input:
        print(line)
    print(time_to_print(puzzle_input))


@puzzle
def part2(puzzle_input: list[str]):
    q = deque()
    for y, row in enumerate(puzzle_input):
        for x, val in enumerate(puzzle_input[y]):
            if val == Piece.EMPTY:
                q.append((x, y))

    while q:
        pos = q.popleft()
        val = puzzle_input[pos[1]][pos[0]]
        if val != Piece.EMPTY:
            continue

        val = check(puzzle_input, pos)
        if val is not None:
            l = list(puzzle_input[pos[1]])
            l[pos[0]] = val
            puzzle_input[pos[1]] = "".join(l)
            adj = xycoords(puzzle_input, pos)
            q.extend(adj)

    broken_traces = 0
    for line in puzzle_input:
        print(line)
        broken_traces += len([item for item in line if item == Piece.EMPTY])
    print(time_to_print(puzzle_input))
    print(f"Broken traces: {broken_traces}/{len(puzzle_input) * len(puzzle_input[0])}")

    i = 0
    all_visited = set()
    for y, row in enumerate(puzzle_input):
        for x, val in enumerate(row):
            visited = set()
            if val == Piece.EMPTY and (x, y) not in visited:
                possible = {(x, y): possibilities(puzzle_input, (x, y))}
                q = deque([(x, y)])
                visited.add((x, y))
                while q:
                    pos = q.popleft()
                    adj = [
                        item
                        for item in xycoords(puzzle_input, pos)
                        if item not in all_visited and item not in visited
                        and puzzle_input[item[1]][item[0]] == Piece.EMPTY
                    ]
                    q.extend(adj)
                    visited.add(pos)
                    possible[pos] = possibilities(puzzle_input, pos)

                if len(visited) > 1:
                    print(f'Region: {i}, {len(visited)}')
                    all_visited |= visited
                    i += 1


if __name__ == "__main__":
    part2()
