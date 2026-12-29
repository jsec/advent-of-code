from copy import deepcopy
from dataclasses import dataclass
from itertools import chain, combinations, product
from typing import NamedTuple

from aoc import Input, Solver


class Item(NamedTuple):
    cost: int
    damage: int
    armor: int


@dataclass
class Player:
    hit_points: int
    damage: int
    armor: int


WEAPONS = [
    Item(8, 4, 0),
    Item(10, 5, 0),
    Item(25, 6, 0),
    Item(40, 7, 0),
    Item(74, 8, 0),
]

ARMOR = [
    Item(13, 0, 1),
    Item(31, 0, 2),
    Item(53, 0, 3),
    Item(75, 0, 4),
    Item(102, 0, 5),
]

RINGS = [
    Item(25, 1, 0),
    Item(50, 2, 0),
    Item(100, 3, 0),
    Item(20, 0, 1),
    Item(40, 0, 2),
    Item(80, 0, 3),
]


def wins_fight(player: Player, boss: Player) -> bool:
    while True:
        # Player round
        boss.hit_points = boss.hit_points + boss.armor - player.damage

        if boss.hit_points <= 0:
            return True

        # Boss round
        player.hit_points = player.hit_points + player.armor - boss.damage

        if player.hit_points <= 0:
            return False


def run(boss: Player):
    armor = chain.from_iterable(combinations(ARMOR, i) for i in range(2))
    rings = chain.from_iterable(combinations(RINGS, i) for i in range(3))
    options = product(WEAPONS, armor, rings)

    winning_costs: list[int] = []
    losing_costs: list[int] = []

    for weapon, armor, rings in options:
        items = [weapon, *armor, *rings]
        cost, damage, armor = (sum(group) for group in zip(*items, strict=True))

        player = Player(hit_points=100, damage=damage, armor=armor)
        player.damage = damage
        player.armor = armor

        won = wins_fight(player, deepcopy(boss))

        if won:
            winning_costs.append(cost)
        else:
            losing_costs.append(cost)

    return winning_costs, losing_costs


class Day21(Solver):
    def __init__(self) -> None:
        lines = Input().parse_as_lines()
        hit_points, damage, armor = [int(line.split(": ")[1]) for line in lines]
        self.boss = Player(hit_points, damage, armor)

    def solve_part_1(self) -> int:
        winning_costs, _ = run(self.boss)
        return min(winning_costs)

    def solve_part_2(self) -> int:
        _, losing_costs = run(self.boss)
        return max(losing_costs)


if __name__ == "__main__":
    Day21().solve()
