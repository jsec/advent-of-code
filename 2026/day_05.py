import itertools

from aoc import Input, Solver


class Day5(Solver):
    def __init__(self) -> None:
        buttons = Input().input.replace("[", "").replace("]", "").split()
        self.input = [self.parse(button) for button in buttons]

    def parse(self, button: str) -> tuple:
        if "->" in button:
            a, b = button.split("->")
            return ("->", a, b)
        if button.startswith("*"):
            return ("*", int(button[1:]))
        if button.startswith("/"):
            return ("/", int(button[1:]))
        if button in ("oct", "bksp"):
            return (button,)

        return ("add", button)

    def press(self, button: tuple, value: int) -> int:
        match button:
            case ("add", a):
                return int(f"{value}{a}")
            case ("*", a):
                return value * a
            case ("/", a):
                return value // a
            case ("->", a, b):
                return int(f"{value}".replace(a, b))
            case ("oct",):
                return int(f"{value:o}")
            case ("bksp",):
                if value < 10:
                    return 0
                return int(f"{value}"[:-1])

        raise Exception("you dun goofed")

    def solve_part_1(self) -> int:
        combos = itertools.product(self.input, repeat=3)
        result = set()

        for combo in combos:
            value = 0

            for button in combo:
                value = self.press(button, value)

            result.add(value)

        return sum(result)

    def solve_part_2(self) -> int:
        return 0


if __name__ == "__main__":
    Day5().solve()
