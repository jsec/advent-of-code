from math import inf

from aoc import Input, Solver
from aoc.geometry import manhattan

DIRECTIONS = {
    "L": (0, -1),
    "R": (0, 1),
    "D": (1, 0),
    "U": (-1, 0),
}


class Day3(Solver):
    def __init__(self) -> None:
        wires = [
            [(step[0], int(step[1:])) for step in line.split(",")]
            for line in Input().parse_as_lines()
        ]

        self.paths = [self.walk(wire) for wire in wires]
        self.intersections = set(self.paths[0]).intersection(*self.paths[1:])

    def walk(self, steps: list[tuple[str, int]]):
        current = (0, 0)
        positions: list[tuple[int, int]] = []

        for direction, distance in steps:
            delta = DIRECTIONS[direction]
            for _ in range(distance):
                current = tuple(a + b for a, b in zip(current, delta, strict=True))
                positions.append(current)

        return positions

    def solve_part_1(self):
        return min(manhattan((0, 0), i) for i in self.intersections)

    def solve_part_2(self):
        result = inf

        for i in self.intersections:
            total = sum([path.index(i) + 1 for path in self.paths])
            if total < result:
                result = total

        return result


if __name__ == "__main__":
    Day3().solve()
