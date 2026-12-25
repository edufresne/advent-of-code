from collections import deque, defaultdict, Counter
from enum import StrEnum, auto, Enum
from typing import Self
from unittest import case

from utils import puzzle, xycoords
from utils.typing import Position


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

def possibilities_map(puzzle_input: list[str], exclusions: dict[Position, set]) -> dict[tuple, set[Piece]]:
    possible = {}
    for y, line in enumerate(puzzle_input):
        for x, val in enumerate(line):
            if val == Piece.EMPTY:
                possible[(x, y)] = possibilities(puzzle_input, (x,y)) - exclusions[(x, y)]
    return possible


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

def has_incomplete_cycle(puzzle_input: list[str]) -> CycleOutcome:
    visited = set()
    for y, line in enumerate(puzzle_input):
        for x, val in enumerate(line):
            if (x, y) in visited or not Piece(val).has_direction:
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


@puzzle
def part2(puzzle_input: list[str]):
    q = deque()
    for y, row in enumerate(puzzle_input):
        for x, val in enumerate(puzzle_input[y]):
            if val == Piece.EMPTY:
                q.append((x, y))

    lay_pieces(puzzle_input, q)
    choices: list[tuple[Position, Piece | str]] = []
    changes = []
    exclusions = defaultdict(set)
    pmap = possibilities_map(puzzle_input, exclusions=exclusions)

    while pmap:
        min_length = min(len(v) for v in pmap.values() if len(v) > 0)
        pos = next((k for k, v in pmap.items() if len(v) == min_length))
        greedy_value = pmap[pos].pop()
        # print(f'Made choice: {pos} -> {greedy_value}')
        choices.append((pos, greedy_value))
        lay_piece(puzzle_input, pos, greedy_value)
        changes.append(lay_pieces(puzzle_input, deque(xycoords(puzzle_input, pos))))
        # print_puzzle(puzzle_input)
        cycle_outcome = has_incomplete_cycle(puzzle_input)
        if cycle_outcome == CycleOutcome.COMPLETE_CYCLE:
            # print('Found complete cycle')
            break
        elif cycle_outcome == CycleOutcome.INCOMPLETE_CYCLE:
            # print('Found incomplete cycle. Backing out changes')
            choices_pos, choice_val = choices.pop()
            exclusions[choices_pos].add(choice_val)
            for change in changes.pop():
                lay_piece(puzzle_input, change, Piece.EMPTY)
            lay_piece(puzzle_input, choices_pos, Piece.EMPTY)

            # print_puzzle(puzzle_input)

        pmap = possibilities_map(puzzle_input, exclusions=exclusions)
        if any(len(v) == 0 for v in pmap.values()):
            print_puzzle(puzzle_input)
            print('Impossible scenario')

    print_puzzle(puzzle_input)



if __name__ == "__main__":
    part2()
