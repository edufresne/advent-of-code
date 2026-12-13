from collections import deque
from enum import StrEnum
from typing import Collection, Self

from utils import puzzle


class Piece(StrEnum):
    LEFT_TO_RIGHT = '-'
    BOTTOM_TO_TOP = '|'
    BOTTOM_TO_RIGHT = 'F'
    BOTTOM_TO_LEFT = '7'
    TOP_TO_LEFT = 'J'
    TOP_TO_RIGHT = 'L'
    OBSTRUCTION = '#'
    EMPTY = '.'

    @classmethod
    def is_down_vertical(cls, p: Self | str) -> bool:
        return p in (cls.BOTTOM_TO_TOP, cls.TOP_TO_RIGHT, cls.TOP_TO_LEFT)

    @classmethod
    def is_up_vertical(cls, p: Self | str) -> bool:
        return p in (cls.BOTTOM_TO_TOP, cls.BOTTOM_TO_RIGHT, cls.BOTTOM_TO_LEFT)

    @classmethod
    def is_right_horizontal(cls, p: Self | str) -> bool:
        return p in (cls.LEFT_TO_RIGHT, cls.BOTTOM_TO_LEFT, cls.TOP_TO_LEFT)

    @classmethod
    def is_left_horizontal(cls, p: Self | str) -> bool:
        return p in (cls.LEFT_TO_RIGHT, cls.BOTTOM_TO_RIGHT, cls.TOP_TO_RIGHT)


def adj_coords(
    grid: list[str] | list[list], pos: tuple[int, int]
) -> list[tuple[int, int]]:
    n_rows = len(grid)
    n_cols = len(grid[0])
    results = []
    if pos[0] > 0:
        results.append((0, pos[1]))
    if pos[0] < n_cols - 1:
        results.append((pos[0] + 1, pos[1]))
    if pos[1] > 0:
        results.append((pos[0], pos[1] - 1))
    if pos[1] < n_rows - 1:
        results.append((pos[0], pos[1] + 1))

    return results




def check(m: list[str], pos: tuple[int, int]) -> str | None:
    # Corners
    if pos == (0,0):
        return Piece.BOTTOM_TO_RIGHT
    elif pos == (len(m[0]) - 1, 0):
        return Piece.BOTTOM_TO_LEFT
    elif pos == (0, len(m) - 1):
        return Piece.TOP_TO_RIGHT
    elif pos == (len(m[0]) - 1, len(m) - 1):
        return Piece.TOP_TO_LEFT

    val_left = '#' if pos[0] == 0 else m[pos[1]][pos[0] - 1]
    val_right = '#' if pos[0] == len(m[0]) - 1 else m[pos[1]][pos[0] + 1]
    val_up = '#' if pos[1] == 0 else m[pos[1] - 1][pos[0]]
    val_down = '#' if pos[1] == len(m) - 1 else m[pos[1] + 1][pos[0]]

    blocked_left = val_left in (Piece.TOP_TO_LEFT, Piece.BOTTOM_TO_LEFT, Piece.OBSTRUCTION, Piece.BOTTOM_TO_TOP)
    blocked_right = val_right in (Piece.TOP_TO_RIGHT, Piece.BOTTOM_TO_RIGHT, Piece.OBSTRUCTION, Piece.BOTTOM_TO_TOP)
    blocked_up = val_up in (Piece.TOP_TO_LEFT, Piece.TOP_TO_RIGHT, Piece.OBSTRUCTION, Piece.LEFT_TO_RIGHT)
    blocked_down = val_down in (Piece.BOTTOM_TO_LEFT, Piece.BOTTOM_TO_RIGHT, Piece.OBSTRUCTION, Piece.LEFT_TO_RIGHT)

    if blocked_left and blocked_up:
        return Piece.BOTTOM_TO_RIGHT
    elif blocked_left and blocked_down:
        return Piece.TOP_TO_RIGHT
    elif blocked_right and blocked_down:
        return Piece.TOP_TO_LEFT
    elif blocked_right and blocked_up:
        return Piece.BOTTOM_TO_LEFT
    elif blocked_right and blocked_left:
        return Piece.LEFT_TO_RIGHT
    elif blocked_up and blocked_down:
        return Piece.BOTTOM_TO_TOP

    if Piece.is_down_vertical(val_down) and Piece.is_up_vertical(val_up):
        return Piece.BOTTOM_TO_TOP
    elif Piece.is_left_horizontal(val_left) and Piece.is_right_horizontal(val_right):
        return Piece.LEFT_TO_RIGHT
    elif Piece.is_up_vertical(val_up) and Piece.is_left_horizontal(val_left):
        return Piece.TOP_TO_LEFT
    elif Piece.is_up_vertical(val_up) and Piece.is_right_horizontal(val_right):
        return Piece.TOP_TO_RIGHT
    elif Piece.is_down_vertical(val_down) and Piece.is_left_horizontal(val_left):
        return Piece.BOTTOM_TO_LEFT
    elif Piece.is_down_vertical(val_down) and Piece.is_right_horizontal(val_right):
        return Piece.BOTTOM_TO_RIGHT

    return None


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
            q.extend(adj_coords(puzzle_input, pos))
            print(q)

        i += 1
    print(time_to_print(puzzle_input))



if __name__ == '__main__':
    part1()