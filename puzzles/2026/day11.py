from utils import puzzle


@puzzle
def part1(puzzle_input: list[str]):
    acc = 2026
    for cmd in puzzle_input:
        vals = cmd.split()
        lhs = vals[2]
        rhs = vals[4]
        if 'if' in vals:
            cond_op = vals[-2]
            cond_rhs = int(vals[-1])
            if (cond_op == '<' and acc >= cond_rhs) or (cond_op == '>' and acc <= cond_rhs):
                continue
        if lhs == 'acc':
            acc += int(rhs)
        elif rhs == 'acc':
            acc = int(lhs) - acc

    print(acc)


@puzzle
def part2(puzzle_input: list[str]):
    acc = 412
    for cmd in puzzle_input:
        vals = cmd.split()
        lhs = vals[2]
        rhs = vals[4]
        if 'if' in vals:
            cond_op = vals[-2]
            cond_rhs = int(vals[-1])
            if (cond_op == '<' and acc >= cond_rhs) or (cond_op == '>' and acc <= cond_rhs):
                continue
        if lhs == 'acc':
            acc += int(rhs)
        elif rhs == 'acc':
            acc = int(lhs) - acc

    print(acc)




if __name__ == '__main__':
    part2()