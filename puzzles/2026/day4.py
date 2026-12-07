from utils import puzzle


def min_instruction_set(seq: str, wildcard="?") -> str:
    """
    Finds the smallest by checking with a candidate size starting with 1 since this is the min and going until the whole
    barcode size (no reoccurring patterns). Start with wildcards. To know you have a reoccurring pattern, simply the
    values at i, i + pattern_size, i + 2*pattern_size ... all need to be the same. If they aren't, then this size of instruction
    set won't work. Iterate through the barcode. r = i % set_size ensures we are always checking against everything in
    # sequence of the pattern size while staying in bounds of the list. We skip wild-cards because they don't cause an
    invalid pattern. If you find a wildcard patching against a character, that wildcard has to become that value. If a value
    is found not to match, then you know this pattern size does not work.
    """
    n = len(seq)
    for pattern_size in range(1, n + 1):
        pattern = [wildcard] * pattern_size
        for i, c in enumerate(seq):
            if c == wildcard:
                continue
            r = i % pattern_size
            if pattern[r] == wildcard:
                pattern[r] = c
            elif pattern[r] != c:
                break
        else:
            return "".join(pattern)
    raise ValueError(f"Invalid input: {seq}")


@puzzle
def part1(puzzle_input: list[str]):
    """
    Count the min instruction length for each bar-code and sum them up. See algorithm above.
    """
    instructions = 0
    for barcode in puzzle_input:
        instruction_set = min_instruction_set(barcode)
        print(f"{barcode}: {instruction_set}, length: {len(instruction_set)}")
        instructions += len(instruction_set)
    print(instructions)


@puzzle
def part2(puzzle_input: list[str]):
    """
    Simply the same algorithm in part1 but just one input concatenated together.
    """
    puzzle_input = "".join(puzzle_input)
    instruction_set = min_instruction_set(puzzle_input)
    print(instruction_set)
    print(len(instruction_set))


if __name__ == "__main__":
    part2()
