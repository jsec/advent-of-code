# pyrefly: ignore-errors[unsupported-operation, not-iterable, bad-argument-type]
from collections import defaultdict
from dataclasses import dataclass
from typing import NamedTuple

from aoc import Input, Solver
from aoc.geometry import Point, halfway
from sympy import Eq, Symbol, linsolve
from sympy.core.relational import Relational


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
        locations: defaultdict[str, list[Rule]] = defaultdict(list)

        for line in lines:
            match line.split():
                case [target, "is", "at", coords]:
                    x, y = [int(n) for n in coords.split(",")]
                    locations[target].append(At((x, y)))
                case [target, "is", coords, "from", origin]:
                    x, y = [int(n) for n in coords.split(",")]
                    locations[target].append(Offset((x, y), origin))
                case [target, "is", "between", a, "and", b]:
                    locations[target].append(Between(a, b))
                case _:
                    raise Exception("missing a rule type")

        return locations

    def solve_part_1(self):
        def solve_for_target(name: str):
            rule = self.locations[name][0]

            match rule:
                case At(point):
                    return point
                case Offset(delta, origin):
                    o = solve_for_target(origin)
                    return (o[0] + delta[0], o[1] + delta[1])
                case Between(a, b):
                    point_a = solve_for_target(a)
                    point_b = solve_for_target(b)
                    return halfway(point_a, point_b)

            raise Exception("no matching rule")

        x, y = solve_for_target("SHOVEL")
        return f"{x},{y}"

    def solve_part_2(self):
        def solve(equations: list[Relational], target: str):
            unknowns = list(set().union(*(eq.free_symbols for eq in equations)))
            (solution,) = linsolve(equations, unknowns)
            return dict(zip(unknowns, solution, strict=True))[Symbol(target)]

        x_equations: list[Relational] = []
        y_equations: list[Relational] = []

        for location, rules in self.locations.items():
            for rule in rules:
                match rule:
                    case At(point):
                        x_equations.append(Eq(Symbol(location), point[0]))
                        y_equations.append(Eq(Symbol(location), point[1]))
                    case Offset(delta, origin):
                        x_equations.append(
                            Eq(Symbol(location), Symbol(origin) + delta[0])
                        )
                        y_equations.append(
                            Eq(Symbol(location), Symbol(origin) + delta[1])
                        )
                    case Between(a, b):
                        x_equations.append(
                            Eq(2 * Symbol(location), Symbol(a) + Symbol(b))
                        )
                        y_equations.append(
                            Eq(2 * Symbol(location), Symbol(a) + Symbol(b))
                        )

        x = solve(x_equations, "X")
        y = solve(y_equations, "X")

        return f"{x},{y}"


if __name__ == "__main__":
    Day7().solve()
