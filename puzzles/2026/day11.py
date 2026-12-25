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


def merge_ranges(ranges: list[range]) -> list[range]:
    ranges = sorted(ranges, key=lambda r: r.start)
    results = []
    for r2 in ranges:
        if not results:
            results.append(r2)
            continue

        r1 = results[-1]
        if r2.start <= r1.stop:
            results.pop()
            results.append(range(r1.start, max(r2.stop, r1.stop)))
        else:
            results.append(r2)

    return results


def normalize_range(x: int, y: int) -> range:
    low, hi = sorted([x, y])
    return range(low, hi + 1)


def reverse_value(i: int, cmd: str) -> int:
    vals = cmd.split()
    lhs = vals[2]
    rhs = vals[4]
    if 'acc' == lhs:
        return i - int(rhs)
    else:
        return - (i - int(lhs))


def reverse_range(r: range, cmd: str) -> range:
    v1 = reverse_value(r.start, cmd)
    v2 = reverse_value(r.stop - 1, cmd)
    return normalize_range(v1, v2)

@puzzle
def part2(puzzle_input: list[str]):
    possibilities = [range(2026, 2027)]
    for i, cmd in enumerate(puzzle_input[::-1]):
        print(f'{i}: {cmd}, {len(possibilities)}')
        vals = cmd.split()
        if 'if' not in cmd:
            possibilities = [reverse_range(r, cmd) for r in possibilities]
        else:
            new_possibilities = []
            condition_op = vals[-2]
            condition_val = int(vals[-1])
            for r in possibilities:
                if condition_op == '<':
                    if r.start >= condition_val:
                        new_possibilities.append(r)
                    elif (r.stop - 1) >= condition_val:
                        new_possibilities.append(range(condition_val, r.stop))

                    potential = reverse_range(r, cmd)
                    if (potential.stop - 1) < condition_val:
                        new_possibilities.append(potential)
                    elif potential.start < condition_val:
                        new_possibilities.append(range(potential.start, condition_val))
                else:
                    if (r.stop - 1) <= condition_val:
                        new_possibilities.append(r)
                    elif r.start <= condition_val:
                        new_possibilities.append(range(r.start, condition_val + 1))

                    potential = reverse_range(r, cmd)
                    if potential.start > condition_val:
                        new_possibilities.append(potential)
                    elif (potential.stop - 1) > condition_val:
                        new_possibilities.append(range(condition_val + 1, potential.stop))

            possibilities = merge_ranges(new_possibilities)

    print(sum((r.stop - r.start) for r in possibilities))


if __name__ == "__main__":
    part2()
