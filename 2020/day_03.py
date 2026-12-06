import math

from aoc import Input, Solver


class Day3(Solver):
    def __init__(self) -> None:
        self.input = Input().parse_as_lines()

    def trees(self, right: int, down: int) -> int:
        width = len(self.input[0])
        count = 0

        for step, row in enumerate(self.input[::down]):
            if row[step * right % width] == "#":
                count += 1

        return count

    def solve_part_1(self) -> int:
        return self.trees(3, 1)

    def solve_part_2(self) -> int:
        slopes = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]
        return math.prod(self.trees(right, down) for right, down in slopes)


if __name__ == "__main__":
    Day3().solve()
