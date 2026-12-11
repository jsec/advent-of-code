from aoc import Input, Solver


class Day11(Solver):
    def __init__(self) -> None:
        self.input = [x.strip().split(" = ")[1] for x in Input().parse_as_lines()]

    def solve_part_1(self) -> int:
        acc = 2026
        for line in self.input:
            if "if" in line:
                line += " else acc"
            acc = eval(line)

        return acc

    def solve_part_2(self) -> int:
        return 0


if __name__ == "__main__":
    Day11().solve()
