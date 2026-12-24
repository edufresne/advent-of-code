import operator
from collections import deque

from utils import puzzle


@puzzle
def part1(puzzle_input: list[str]):
    acc = 2026
    for cmd in puzzle_input:
        vals = cmd.split()
        lhs = vals[2]
        rhs = vals[4]
        if "if" in vals:
            cond_op = vals[-2]
            cond_rhs = int(vals[-1])
            if (cond_op == "<" and acc >= cond_rhs) or (
                cond_op == ">" and acc <= cond_rhs
            ):
                continue
        if lhs == "acc":
            acc += int(rhs)
        elif rhs == "acc":
            acc = int(lhs) - acc

    print(acc)


@puzzle
def part2(puzzle_input: list[str]):
    """
2026
2385
2384, 2385
2384, 2385
2380, 2381, 2384, 2385

    """
    possibilities = [2026]
    for i, cmd in enumerate(puzzle_input[::-1]):
        print(f'{i}: {cmd}, possibilities: {len(possibilities)}')
        vals = cmd.split()
        lhs = vals[2]
        rhs = vals[4]
        if 'if' not in cmd:
            if 'acc' == lhs:
                possibilities = {p - int(rhs) for p in possibilities}
            else:
                possibilities = {-(p - int(lhs)) for p in possibilities}
        else:
            new_possibilities = set()
            condition_op = operator.gt if vals[-2] == '>' else operator.lt
            condition_val = int(vals[-1])
            for p in possibilities:
                if 'acc' == rhs:
                    potential_val = -1 * (p - int(lhs))
                    if condition_op(potential_val, condition_val):
                        new_possibilities.add(potential_val)
                    if not condition_op(p, condition_val):
                        new_possibilities.add(p)
                else:
                    potential_val = p - int(rhs)
                    if condition_op(potential_val, condition_val):
                        new_possibilities.add(potential_val)
                    if not condition_op(p, condition_val):
                        new_possibilities.add(p)
            possibilities = new_possibilities

    print(len(possibilities))




if __name__ == "__main__":
    part2()
