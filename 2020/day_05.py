from aoc import Input, Solver

TO_BINARY = str.maketrans("FBLR", "0101")


class Day5(Solver):
    def __init__(self) -> None:
        self.input = [
            int(line.translate(TO_BINARY), 2) for line in Input().parse_as_lines()
        ]

    def solve_part_1(self) -> int:
        return max(self.input)

    def solve_part_2(self) -> int:
        seats = set(self.input)
        return next(i for i in range(min(seats), max(seats)) if i not in seats)


if __name__ == "__main__":
    Day5().solve()
