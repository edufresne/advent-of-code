import graphlib
from collections import defaultdict
from dataclasses import dataclass
from dis import Instruction
from enum import Enum, auto
from typing import Self

from utils import puzzle


def is_at(instruction: str) -> tuple[list[str], tuple[int, int]]:
    parts = instruction.split()
    coords = parts[-1].split(',')
    return [parts[0]], (int(coords[0]), int(coords[1]))

def diff(solved_vals: dict, instruction: str) -> tuple[list[str], tuple[int, int] | None]:
    parts = instruction.split()
    result = parts[0]
    val = parts[-1]
    if val not in solved_vals:
        return [val], None
    diffs = parts[2]
    x_diff, y_diff = diffs.split(',')
    x_diff, y_diff = int(x_diff), int(y_diff)
    return [result], (solved_vals[val][0] + x_diff, solved_vals[val][1] + y_diff)


def between(solved_vals: dict, instruction: str) -> tuple[list[str], tuple[int, int] | None]:
    parts = instruction.split()
    mid1 = parts[-1]
    mid2 = parts[-3]
    not_found_vals = [item for item in [mid1, mid2] if item not in solved_vals]
    if not_found_vals:
        return not_found_vals, None

    return [parts[0]], ((solved_vals[mid1][0] + solved_vals[mid2][0]) // 2, (solved_vals[mid1][1] + solved_vals[mid2][1]) // 2)

@puzzle
def part1(puzzle_input: list[str]):
    solved_vals = {}
    instructions_map = {
        item.split()[0]: item for item in puzzle_input
    }
    stack = ['SHOVEL']
    while stack:
        to_solve = stack[-1]
        instruction = instructions_map[to_solve]
        if 'between' in instruction:
            vals, answer = between(solved_vals, instruction)
        elif 'from' in instruction:
            vals, answer = diff(solved_vals, instruction)
        else:
            vals, answer = is_at(instruction)
        if answer:
            solved_vals |= {val: answer for val in vals}
            stack.pop()
        else:
            stack.extend(vals)

    print(solved_vals['SHOVEL'])

@puzzle
def part2(puzzle_input: list[str]):
    dep_graph = defaultdict(set)
    instruction_graph = {}
    for instruction in puzzle_input:
        parts = instruction.split()
        lhs = parts[0]
        instruction_graph[lhs] = instruction
        if 'is at' in instruction:
            dep_graph[lhs] = set()
        elif 'between' in instruction:
            parts = instruction.split()
            mid1 = parts[-1]
            mid2 = parts[-3]
            dep_graph[lhs].add(mid1)
            dep_graph[lhs].add(mid2)
        elif 'from' in instruction:
            parts = instruction.split()
            other = parts[-1]
            dep_graph[lhs].add(other)
    g = graphlib.TopologicalSorter(dep_graph)
    solved_vals = {}
    l = list(g.static_order())
    for item in l:
        print(item)
        instruction = instruction_graph[item]
        parts = instruction.split()
        if 'between' in instruction:
            parts = instruction.split()
            mid1 = parts[-1]
            mid2 = parts[-3]
            solved_vals[item] = (solved_vals[mid1][0] + solved_vals[mid2][0]) // 2, (solved_vals[mid1][1] + solved_vals[mid2][1]) // 2
        elif 'from' in instruction:
            val = parts[-1]
            diffs = parts[2]
            x_diff, y_diff = diffs.split(',')
            x_diff, y_diff = int(x_diff), int(y_diff)
            solved_vals[item] = solved_vals[val][0] + x_diff, solved_vals[val][1] + y_diff
        else:
            coords = parts[-1].split(',')
            solved_vals[item] = int(coords[0]), int(coords[1])



if __name__ == '__main__':
    part2()