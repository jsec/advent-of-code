from dataclasses import dataclass, field

from aoc import Input, Solver


@dataclass
class Ingredient:
    name: str = field(default_factory=str)
    capacity: int = field(default_factory=int)
    durability: int = field(default_factory=int)
    flavor: int = field(default_factory=int)
    texture: int = field(default_factory=int)
    calories: int = field(default_factory=int)

    def amt_capacity(self, amt: int):
        return self.capacity * amt

    def amt_durability(self, amt: int):
        return self.durability * amt

    def amt_flavor(self, amt: int):
        return self.flavor * amt

    def amt_texture(self, amt: int):
        return self.texture * amt

    def amt_calories(self, amt: int):
        return self.calories * amt


def parse_input():
    ingredients: list[Ingredient] = []
    raw_input = Input().parse_as_lines()

    for i in raw_input:
        ingredient = Ingredient()
        name, raw_props = i.split(": ")
        ingredient.name = name

        props = raw_props.split(", ")

        for p in props:
            prop, value = p.split(" ")
            setattr(ingredient, prop, int(value))

        ingredients.append(ingredient)

    return ingredients


def run(
    ingredients: list[Ingredient],
    remaining: int,
    amounts: list[int],
    check_cals: bool = False,
):
    if len(amounts) == len(ingredients) - 1:
        amounts = [*amounts, remaining]
        return calculate(ingredients, amounts, check_cals)

    result = 0

    for a in range(remaining + 1):
        total = run(ingredients, remaining - a, [*amounts, a], check_cals)

        if total > result:
            result = total

    return result


def calculate(
    ingredients: list[Ingredient], amounts: list[int], check_cals: bool = False
):
    capacities = []
    durabilities = []
    flavors = []
    textures = []
    calories = []

    for i in range(len(ingredients)):
        amt = amounts[i]
        ingredient = ingredients[i]

        capacities.append(ingredient.amt_capacity(amt))
        durabilities.append(ingredient.amt_durability(amt))
        flavors.append(ingredient.amt_flavor(amt))
        textures.append(ingredient.amt_texture(amt))
        calories.append(ingredient.amt_calories(amt))

    if check_cals and sum(calories) != 500:
        return 0

    capacity = max(sum(capacities), 0)
    durability = max(sum(durabilities), 0)
    flavor = max(sum(flavors), 0)
    texture = max(sum(textures), 0)

    return capacity * durability * flavor * texture


class Day15(Solver):
    def __init__(self) -> None:
        self.ingredients = parse_input()

    def solve_part_1(self) -> int:
        return run(self.ingredients, 100, [])

    def solve_part_2(self) -> int:
        return run(self.ingredients, 100, [], check_cals=True)


if __name__ == "__main__":
    Day15().solve()
