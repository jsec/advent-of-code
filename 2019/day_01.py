from aoc import Input, Solver


class Day1(Solver):
    def __init__(self) -> None:
        self.modules = [int(x) for x in Input().parse_as_lines()]

    def calculate(self, mass) -> int:
        return (mass // 3) - 2

    def recursive_calculate(self, mass) -> int:
        result = []

        while mass > 0:
            result.append(mass)
            mass = self.calculate(mass)

        return sum(result[1:])

    def solve_part_1(self) -> int:
        return sum(self.calculate(x) for x in self.modules)

    def solve_part_2(self) -> int:
        return sum(self.recursive_calculate(x) for x in self.modules)


if __name__ == "__main__":
    Day1().solve()
