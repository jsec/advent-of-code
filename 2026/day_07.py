from collections import defaultdict
from dataclasses import dataclass
from typing import NamedTuple

from aoc import Input, Solver
from aoc.geometry import Point, halfway


class At(NamedTuple):
    point: Point


class Offset(NamedTuple):
    delta: Point
    origin: str


class Between(NamedTuple):
    a: str
    b: str


type Rule = At | Offset | Between


@dataclass
class Node:
    name: str
    position: tuple[int, int] | None


class Day7(Solver):
    def __init__(self) -> None:
        self.locations = self.parse_instructions(Input().parse_as_lines())

    def parse_instructions(self, lines: list[str]):
        locations: defaultdict[str, Rule] = defaultdict()

        for line in lines:
            match line.split():
                case [target, "is", "at", coords]:
                    x, y = [int(n) for n in coords.split(",")]
                    locations[target] = At((x, y))
                case [target, "is", coords, "from", origin]:
                    x, y = [int(n) for n in coords.split(",")]
                    locations[target] = Offset((x, y), origin)
                case [target, "is", "between", a, "and", b]:
                    locations[target] = Between(a, b)
                case _:
                    raise Exception("missing a rule type")

        return locations

    def solve_for_target(self, name: str):
        rule = self.locations[name]

        match rule:
            case At(point):
                return point
            case Offset(delta, origin):
                o = self.solve_for_target(origin)
                return (o[0] + delta[0], o[1] + delta[1])
            case Between(a, b):
                point_a = self.solve_for_target(a)
                point_b = self.solve_for_target(b)
                return halfway(point_a, point_b)

        raise Exception("no matching rule")

    def solve_part_1(self):
        x, y = self.solve_for_target("SHOVEL")
        return f"{x},{y}"

    def solve_part_2(self) -> int:
        return 0


if __name__ == "__main__":
    Day7().solve()
