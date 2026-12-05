from dataclasses import dataclass

from aoc import Input, Solver


@dataclass()
class Password:
    char: str
    low: int
    high: int
    password: str


class Day2(Solver):
    def __init__(self) -> None:
        self.passwords = [self.parse_line(line) for line in Input().parse_as_lines()]

    def parse_line(self, line: str) -> Password:
        constraints, password = line.split(": ")
        rule, char = constraints.split(" ")
        low, high = [int(x) for x in rule.split("-")]

        return Password(char, low, high, password)

    def solve_part_1(self) -> int:
        result = 0

        for p in self.passwords:
            count = p.password.count(p.char)
            if count >= p.low and count <= p.high:
                result += 1

        return result

    def solve_part_2(self) -> int:
        result = 0

        for p in self.passwords:
            if p.password[p.low - 1] == p.char and p.password[p.high - 1] != p.char:
                result += 1

            if p.password[p.low - 1] != p.char and p.password[p.high - 1] == p.char:
                result += 1

        return result


if __name__ == "__main__":
    Day2().solve()
