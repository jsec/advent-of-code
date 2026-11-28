from collections import defaultdict
from typing import override

from util.input import Input
from util.solver import Solver

Beams = dict[int, int]


class Day7(Solver):
    rows: list[str]
    start: int

    def __init__(self) -> None:
        lines = Input(7).parse_as_lines()
        self.start = lines.pop(0).index("S")
        self.rows = [row for row in lines if "^" in row]

    def traverse(self):
        result = 0
        beams: Beams = {self.start: 1}

        for row in self.rows:
            next_beams: Beams = defaultdict(int)

            for idx, count in beams.items():
                if row[idx] == "^":
                    result += 1
                    next_beams[idx - 1] += count
                    next_beams[idx + 1] += count
                else:
                    next_beams[idx] += count

            beams = next_beams

        return result, beams

    @override
    def solve_part_1(self) -> int:
        result, _ = self.traverse()
        return result

    @override
    def solve_part_2(self) -> int:
        _, beams = self.traverse()
        return sum(beams[idx] for idx in beams)


if __name__ == "__main__":
    Day7().solve()
