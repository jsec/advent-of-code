import math
from collections import Counter

from aoc import Input, Solver


class Day1(Solver):
    def __init__(self) -> None:
        self.input = [int(line) for line in Input().parse_as_lines()]

    def solve_part_1(self) -> int:
        most_common = [i[0] for i in Counter(self.input).most_common(3)]
        return math.prod(most_common)

    def solve_part_2(self) -> int:
        least_common = [i[0] for i in Counter(self.input).most_common()[-3:]]
        return math.prod(least_common)


if __name__ == "__main__":
    Day1().solve()
