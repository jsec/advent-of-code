from dataclasses import dataclass

from aoc import Input, Solver


@dataclass
class Lookup:
    last: int | None
    penultimate: int | None


class Day15(Solver):
    def __init__(self) -> None:
        self.input = [int(x) for x in Input().split_by_delimiter(",")]

    def run(self, turns: int) -> int:
        lookup = [0] * turns

        for idx, num in enumerate(self.input[:-1]):
            lookup[num] = idx + 1

        current = self.input[-1]

        for previous in range(len(self.input), turns):
            last_seen = lookup[current]
            lookup[current] = previous
            current = previous - last_seen if last_seen else 0

        return current

    def solve_part_1(self) -> int:
        return self.run(2020)

    def solve_part_2(self) -> int:
        return self.run(30000000)


if __name__ == "__main__":
    Day15().solve()
