from utils import puzzle
from utils.grid import Direction, shortest_path


def parse(puzzle_input: list[str]) -> tuple[dict, dict]:
    puzzle_input = [l for l in puzzle_input if l.strip()]
    room_name = None
    mundane = []
    recursive = []
    mundanes, recursives = {}, {}
    for line in puzzle_input:
        if line.startswith('Room'):
            if room_name is not None:
                mundanes[room_name] = mundane
                recursives[room_name] = recursive
            room_name = line[6]
            mundane = []
            recursive = []
        elif '#' in line or '.' in line:
            mundane.append(line)
        else:
            recursive.append(line)

    mundanes[room_name] = mundane
    recursives[room_name] = recursive

    return recursives, mundanes


def weights_for_mundane(mundane: list[str]) -> dict[tuple[Direction, Direction], int]:
    dirs = [
        (Direction.LEFT, Direction.RIGHT),
        (Direction.UP, Direction.DOWN),
        (Direction.LEFT, Direction.UP),
        (Direction.LEFT, Direction.DOWN),
    ]
    pos_from_dir = {
        Direction.LEFT: (0, len(mundane[0]) // 2),
        Direction.RIGHT: (len(mundane) - 1, len(mundane) // 2),
        Direction.UP: (len(mundane) // 2, 0),
        Direction.DOWN: (len(mundane) // 2, len(mundane) - 1)
    }
    results = {}
    for i, (start, end) in enumerate(dirs):
        start_pos = pos_from_dir[start]
        end_pos = pos_from_dir[end]
        results[(start, end)] = shortest_path(mundane, start_pos, end_pos)

    return results



@puzzle
def part1(puzzle_input: list[str]):
    recursives, mundanes = parse(puzzle_input)
    print(recursives)
    print(mundanes)
    weights = {k: weights_for_mundane(v) for k, v in mundanes.items()}





if __name__ == '__main__':
    part1()