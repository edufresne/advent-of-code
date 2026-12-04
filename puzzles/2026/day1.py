import heapq
from collections import Counter
import math

from utils import puzzle


@puzzle
def part1(puzzle_input: list[str]):
    """
    Under the hood this uses a hash map to count all of the items, then feeds them into a max heap.
    The max heap under the hood allows for the most occurring items to easily be pulled out in order.
    Runs in O(klogn)
    """
    counter = Counter(puzzle_input)
    results = [int(item[0]) for item in counter.most_common(3)]
    print(math.prod(results))


@puzzle
def part2(puzzle_input: list[str]):
    """
    This one uses a minheap instead. Runs in O(klogn)
    """
    counter = Counter(puzzle_input)
    results = [
        int(item[0]) for item in heapq.nsmallest(3, counter.items(), key=lambda x: x[1])
    ]
    print(math.prod(results))


if __name__ == "__main__":
    part2()
