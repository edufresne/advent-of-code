from collections import deque
from enum import StrEnum, auto, Enum
from typing import Collection, Self
from unittest import case

from utils import puzzle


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
    LEFT_TO_RIGHT = '-'
    BOTTOM_TO_TOP = '|'
    BOTTOM_TO_RIGHT = 'F'
    BOTTOM_TO_LEFT = '7'
    TOP_TO_LEFT = 'J'
    TOP_TO_RIGHT = 'L'
    OBSTRUCTION = '#'
    EMPTY = '.'

    def connects(self, piece: Self, direction: Direction) -> bool:
        d_map = {
            Direction.UP: (self.BOTTOM_TO_TOP, self.TOP_TO_LEFT, self.TOP_TO_RIGHT),
            Direction.DOWN: (self.BOTTOM_TO_TOP, self.BOTTOM_TO_LEFT, self.BOTTOM_TO_RIGHT),
            Direction.RIGHT: (self.LEFT_TO_RIGHT, self.BOTTOM_TO_RIGHT, self.TOP_TO_RIGHT),
            Direction.LEFT: (self.LEFT_TO_RIGHT, self.BOTTOM_TO_LEFT, self.TOP_TO_LEFT)
        }
        return self in d_map[direction] and piece in d_map[direction.opposite]



def adj_coords(
    grid: list[str] | list[list], pos: tuple[int, int]
) -> list[tuple[int, int]]:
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





def check(m: list[str], pos: tuple[int, int]) -> str | None:
    possible = set({p for p in Piece if p not in (Piece.EMPTY, Piece.OBSTRUCTION)})
    val_left = '#' if pos[0] == 0 else m[pos[1]][pos[0] - 1]
    val_right = '#' if pos[0] == len(m[0]) - 1 else m[pos[1]][pos[0] + 1]
    val_up = '#' if pos[1] == 0 else m[pos[1] - 1][pos[0]]
    val_down = '#' if pos[1] == len(m) - 1 else m[pos[1] + 1][pos[0]]
    blocked_left = val_left in (Piece.TOP_TO_LEFT, Piece.BOTTOM_TO_LEFT, Piece.OBSTRUCTION, Piece.BOTTOM_TO_TOP)
    blocked_right = val_right in (Piece.TOP_TO_RIGHT, Piece.BOTTOM_TO_RIGHT, Piece.OBSTRUCTION, Piece.BOTTOM_TO_TOP)
    blocked_up = val_up in (Piece.TOP_TO_LEFT, Piece.TOP_TO_RIGHT, Piece.OBSTRUCTION, Piece.LEFT_TO_RIGHT)
    blocked_down = val_down in (Piece.BOTTOM_TO_LEFT, Piece.BOTTOM_TO_RIGHT, Piece.OBSTRUCTION, Piece.LEFT_TO_RIGHT)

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
        raise ValueError('Impossible scenario')

    return possible.pop() if len(possible) == 1 else None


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

    i = 0
    while q:
        print(f'Iteration: {i}')
        for line in puzzle_input:
            print(line)
        pos = q.popleft()
        val = puzzle_input[pos[1]][pos[0]]
        if val != Piece.EMPTY:
            continue

        val = check(puzzle_input, pos)
        if val is not None:
            l = list(puzzle_input[pos[1]])
            l[pos[0]] = val
            puzzle_input[pos[1]] = "".join(l)
            adj = adj_coords(puzzle_input, pos)
            q.extend(adj)

        i += 1
    print(time_to_print(puzzle_input))



if __name__ == '__main__':
    part1()