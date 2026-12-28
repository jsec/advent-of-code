import copy
import math
import re
from dataclasses import dataclass, field
from itertools import permutations

from aoc import Input, Solver


@dataclass
class Vector:
    x: int = 0
    y: int = 0
    z: int = 0

    def total(self) -> int:
        return abs(self.x) + abs(self.y) + abs(self.z)

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def __str__(self) -> str:
        return f"<x={self.x:3}, y={self.y:3}, z={self.z:3}>"


@dataclass
class Moon:
    position: Vector
    velocity: Vector = field(default_factory=Vector)

    def energy(self):
        return self.position.total() * self.velocity.total()

    def __str__(self) -> str:
        return f"pos={self.position}, vel={self.velocity}"


def parse_moon(line: str) -> Moon:
    x, y, z = map(int, re.findall(r"-?\d+", line))
    return Moon(Vector(x, y, z))


def delta(n: int) -> int:
    return (n > 0) - (n < 0)


def calculate_velocity(moons: list[Moon]) -> list[Moon]:
    for a, b in permutations(moons, 2):
        a.velocity += Vector(
            delta(b.position.x - a.position.x),
            delta(b.position.y - a.position.y),
            delta(b.position.z - a.position.z),
        )

    return moons


def find_cycles(starting_moons: list[Moon]):
    x = -1
    y = -1
    z = -1
    steps = 1

    moons = copy.deepcopy(starting_moons)

    while x < 0 or y < 0 or z < 0:
        moons = step(moons)

        comparator = list(zip(starting_moons, moons, strict=True))

        found_x = all(
            a.position.x == b.position.x and a.velocity.x == b.velocity.x
            for a, b in comparator
        )
        found_y = all(
            a.position.y == b.position.y and a.velocity.y == b.velocity.y
            for a, b in comparator
        )
        found_z = all(
            a.position.z == b.position.z and a.velocity.z == b.velocity.z
            for a, b in comparator
        )

        if x < 0 and found_x:
            x = steps
        if y < 0 and found_y:
            y = steps
        if z < 0 and found_z:
            z = steps

        steps += 1

    return [x, y, z]


def step(moons: list[Moon]) -> list[Moon]:
    moons = calculate_velocity(moons)

    for moon in moons:
        moon.position += moon.velocity

    return moons


class Day12(Solver):
    def __init__(self) -> None:
        lines = [i.replace("<", "").replace(">", "") for i in Input().parse_as_lines()]
        self.input = [parse_moon(line) for line in lines]

    def solve_part_1(self) -> int:
        moons = self.input.copy()

        for _ in range(1000):
            moons = step(moons)

        return sum([moon.energy() for moon in moons])

    def solve_part_2(self) -> int:
        cycles = find_cycles(self.input)
        return math.lcm(*cycles)


if __name__ == "__main__":
    Day12().solve()
