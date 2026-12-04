from utils import puzzle


@puzzle
def part1(puzzle_input: list[str]):
    """
    A common Google problem. Simply iterate through the 2d array for each point. At a point, draw a 45deg line until you
    are out of bounds. If you hit something, then you simply just need to check the two other corners which are the two
    parts of the line segment flipped. If both are a corner, then you have a square.
    """
    squares = 0
    for y, val in enumerate(puzzle_input):
        for x, val2 in enumerate(puzzle_input[y]):
            if val2 == "#":
                diagonal_y, diagonal_x = y + 1, x + 1
                while diagonal_y < len(puzzle_input) and diagonal_x < len(
                    puzzle_input[y]
                ):
                    if (
                        puzzle_input[diagonal_y][diagonal_x] == "#"
                        and puzzle_input[diagonal_y][x] == "#"
                        and puzzle_input[y][diagonal_x] == "#"
                    ):
                        squares += 1
                    diagonal_x += 1
                    diagonal_y += 1

    print(squares)


@puzzle
def part2(puzzle_input: list[str]):
    """
    Similar but it not being a grid means you need to compare against not just a 45 degree line but any line. This
    algorithm works by searching through the 2d array and when you find a point, check as if it's the top-most, left-most
    part of a square. Find the next corner by iterating everything right and down. For any second corner found, you now
    can check to see if a third corner is by simply finding the adjacent corner to the top-left point. This is done by
    taking the x,y diffs and inverting them against the top-left point. If you find a third corner, the last is simply
    the same diffs but done on one of the top-right or bottom-left points. If the 4th corner is found, you have a square.

    """
    squares = 0
    for y, y_val in enumerate(puzzle_input):
        for x, x_val in enumerate(puzzle_input[y]):
            if x_val == "#":
                for y2 in range(y, len(puzzle_input)):
                    for x2 in range(x + 1, len(puzzle_input[y])):
                        if puzzle_input[y2][x2] == "#":
                            diffy = y2 - y
                            diffx = x2 - x
                            adj_corner_x = x - diffy
                            adj_corner_y = y + diffx
                            if (
                                adj_corner_x >= 0
                                and adj_corner_y < len(puzzle_input)
                                and puzzle_input[adj_corner_y][adj_corner_x] == "#"
                            ):
                                last_corner_x = adj_corner_x + diffx
                                last_corner_y = adj_corner_y + diffy
                                if (
                                    last_corner_x < len(puzzle_input[y])
                                    and last_corner_y < len(puzzle_input)
                                    and puzzle_input[last_corner_y][last_corner_x]
                                    == "#"
                                ):
                                    squares += 1

    print(squares)


if __name__ == "__main__":
    part2()
