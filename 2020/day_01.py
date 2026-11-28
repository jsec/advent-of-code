from itertools import combinations
from math import prod

from aoc import Input


def solve(puzzle: list[int], count: int) -> int:
    for items in combinations(puzzle, count):
        if sum(items) == 2020:
            return prod(items)

    return -1


puzzle = [int(line) for line in Input().parse_as_lines()]

print("P1:", solve(puzzle, 2))
print("P2:", solve(puzzle, 3))
