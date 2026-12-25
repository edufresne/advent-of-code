from collections import deque, defaultdict, Counter
from dataclasses import dataclass
from enum import StrEnum, auto, Enum
from itertools import product
from typing import Self
from unittest import case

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

    @property
    def has_direction(self) -> bool:
        return self not in (self.EMPTY, self.OBSTRUCTION)

    @property
    def directions(self) -> tuple[Direction, Direction]:
        match self:
            case self.LEFT_TO_RIGHT:
                return Direction.LEFT, Direction.RIGHT
            case self.BOTTOM_TO_TOP:
                return Direction.DOWN, Direction.UP
            case self.TOP_TO_LEFT:
                return Direction.UP, Direction.LEFT
            case self.TOP_TO_RIGHT:
                return Direction.RIGHT, Direction.UP
            case self.BOTTOM_TO_RIGHT:
                return Direction.DOWN, Direction.RIGHT
            case self.BOTTOM_TO_LEFT:
                return Direction.LEFT, Direction.DOWN
        raise ValueError(f'Direction: {self} has no directions.')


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


def place_pieces(m: list[str], possibilities: dict) -> dict:
    result = {}
    for k, v in possibilities.items():
        if len(v) == 1:
            m[k[1]][k[0]] = v.pop()
        else:
            result[k] = v
    return result


def lay_piece(puzzle_input: list[str], pos: tuple[int, int], value: str):
    l = list(puzzle_input[pos[1]])
    l[pos[0]] = value
    puzzle_input[pos[1]] = "".join(l)

def lay_pieces(puzzle_input: list[str], q: deque) -> list[tuple]:
    changes = []
    while q:
        pos = q.popleft()
        val = puzzle_input[pos[1]][pos[0]]
        if val != Piece.EMPTY:
            continue

        val = check(puzzle_input, pos)
        if val is not None:
            lay_piece(puzzle_input, pos, val)
            changes.append(pos)
            adj = xycoords(puzzle_input, pos)
            q.extend(adj)
    return changes

def traverse(pos: tuple[int, int], direction: Direction) -> tuple[int, int]:
    match direction:
        case Direction.LEFT:
            return pos[0] - 1, pos[1]
        case Direction.RIGHT:
            return pos[0] + 1, pos[1]
        case Direction.DOWN:
            return pos[0], pos[1] + 1
        case Direction.UP:
            return pos[0], pos[1] - 1



class CycleOutcome(Enum):
    INCOMPLETE_CYCLE = auto()
    COMPLETE_CYCLE = auto()
    NO_CYCLE = auto()

def has_incomplete_cycle(puzzle_input: list[str], starts: list[tuple[int, int]]) -> CycleOutcome:
    visited = set()
    for x, y in starts:
        if (x, y) in visited or not Piece(puzzle_input[y][x]).has_direction:
            continue

        current = (x, y)
        last_direction = None
        visited_cycle = {(x, y)}
        cycle = True
        while True:
            val = Piece(puzzle_input[current[1]][current[0]])
            if val == Piece.EMPTY:
                cycle = False
                break
            directions = val.directions
            if last_direction is None:
                direction = directions[0]
            else:
                direction = next(d for d in directions if d != last_direction.opposite)
            current = traverse(current, direction)
            if current in visited_cycle:
                break

            last_direction = direction
            visited_cycle.add(current)
        if cycle:
            filled_in_squares = sum(0 if c == '#' else 1 for s in puzzle_input for c in s)
            return CycleOutcome.COMPLETE_CYCLE if len(visited_cycle) == filled_in_squares else CycleOutcome.INCOMPLETE_CYCLE

        visited |= visited_cycle
    return CycleOutcome.NO_CYCLE


def print_puzzle(puzzle_input: list[str]) -> None:
    for line in puzzle_input:
        print(line)


def try_piece(
    puzzle_input: list[str], pos: tuple[int, int], piece: Piece
) -> tuple[list[str], CycleOutcome] | None:
    """The board after laying piece and everything it forces, or None if that is impossible."""
    board = puzzle_input.copy()
    lay_piece(board, pos, piece)
    try:
        changes = lay_pieces(board, deque(xycoords(board, pos)))
    except ValueError:  # Impossible scenario
        return None
    cycle_outcome = has_incomplete_cycle(board, [pos, *changes])
    return None if cycle_outcome == CycleOutcome.INCOMPLETE_CYCLE else (board, cycle_outcome)


def solve(puzzle_input: list[str]) -> list[str]:
    # Each entry is a whole board, so backing out a bad guess is just popping the next one.
    stack = [puzzle_input]
    while stack:
        board = stack.pop()
        progress = True
        while progress:
            progress = False
            options = []
            for y, x in product(range(len(board)), range(len(board[0]))):
                if board[y][x] != Piece.EMPTY:
                    continue
                options = [
                    result
                    for piece in possibilities(board, (x, y))
                    if (result := try_piece(board, (x, y), piece))
                ]
                for solved, cycle_outcome in options:
                    if cycle_outcome == CycleOutcome.COMPLETE_CYCLE:
                        return solved
                if not options:
                    break
                if len(options) == 1:
                    board = options[0][0]
                    progress = True
            if not options:
                break
        # Nothing is forced any more, so guess. No options left means this board is a dead end.
        stack.extend(option for option, _ in options)
    raise ValueError("No single loop fits this board")


@puzzle
def part2(puzzle_input: list[str]):
    solved = solve(puzzle_input)
    print_puzzle(solved)
    print(time_to_print(solved))


if __name__ == "__main__":
    example = ["...#..", "......", "F...F.", "L..7..", "......", "...#.."]
    assert time_to_print(solve(example)) == 662985
    part2()
