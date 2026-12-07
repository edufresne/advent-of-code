import itertools
from collections import deque
from dataclasses import dataclass
from enum import Enum, auto
from typing import Self

from utils import puzzle


class ButtonOp(Enum):
    APPEND = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    REPLACE = auto()
    OCTAL = auto()
    BACKSPACE = auto()


@dataclass
class Button:
    id: int
    op: ButtonOp
    val: int | None = None
    val2: int | None = None

    def __hash__(self):
        return hash(self.id)

    @classmethod
    def from_str(cls, id_: int, val: str) -> Self:
        val = val[1:-1]
        if val == "bksp":
            return Button(id_, ButtonOp.BACKSPACE)
        elif val == "oct":
            return Button(id_, ButtonOp.OCTAL)
        elif "*" in val:
            return Button(id_, ButtonOp.MULTIPLY, int(val[1:]))
        elif "/" in val:
            return Button(id_, ButtonOp.DIVIDE, int(val[1:]))
        elif "->" in val:
            vals = val.split("->")
            return Button(id_, ButtonOp.REPLACE, int(vals[0]), int(vals[1]))
        elif val.isdigit():
            return Button(id_, ButtonOp.APPEND, int(val))

        raise ValueError(f"Cannot parse: {val}")

    def press(self, current_val: str, max_digits: int | None = None) -> str:
        if self.op == ButtonOp.BACKSPACE:
            result = "0" if len(current_val) == 1 else current_val[:1]
        elif self.op == ButtonOp.APPEND:
            result = current_val + str(self.val)
        elif self.op == ButtonOp.MULTIPLY:
            result = str(int(current_val) * self.val)
        elif self.op == ButtonOp.DIVIDE:
            result = str(int(current_val) // self.val)
        elif self.op == ButtonOp.REPLACE:
            result = current_val.replace(str(self.val), str(self.val2))
        elif self.op == ButtonOp.OCTAL:
            result = oct(int(current_val))[2:]
        else:
            raise ValueError("Invalid op")
        return (
            result if max_digits is None or len(result) <= max_digits else current_val
        )


@puzzle
def part1(puzzle_input: list[str]):
    """
    Can brute force since you only need to do 1-3 button presses. Simply just iterate through all permutations with
    duplicates allowed and sum the values that you find. Runs at O(n^k) where k is the number of button presses and n is
    number of buttons.
    """
    buttons = {Button.from_str(i, val) for i, val in enumerate(puzzle_input[0].split())}
    all_combos = itertools.chain.from_iterable(
        (itertools.product(buttons, repeat=i) for i in range(1, 4))
    )
    values = {}
    for combo in all_combos:
        current_val = "0"
        for button in combo:
            current_val = button.press(current_val)
        values[int(current_val)] = combo

    for k, v in sorted(values.items(), key=lambda item: item[0]):
        print(f"{k}: {v}")

    print(sum(values))


@puzzle
def part2(puzzle_input: list[str]):
    """
    The bound now isn't the number of presses but the result. You can do either DFS or BFS (I chose BFS). Start with a
    queue with a single button press. Deque each and see the resultant value. If it's something you haven't seen before,
    this is a new path so add the current combo with an added button to the end of the queue. If you get to the same
    number something else already derived, there's no need to continue because any button presses after have the same
    result regardless of how you got there. Eventually paths stop because either everything has already been visited or
    you are creating values larger than 4 digits. Runs at O(knlogn)
    """
    buttons = {Button.from_str(i, val) for i, val in enumerate(puzzle_input[0].split())}
    visited = {0}
    q = deque([button] for button in buttons)
    while q:
        combo = q.popleft()
        val = "0"
        for button in combo:
            val = button.press(val, max_digits=4)
        if int(val) not in visited:
            visited.add(int(val))
            q.extend([combo + [button] for button in buttons])

    print(sum(visited))


if __name__ == "__main__":
    part2()
