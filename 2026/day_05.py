import itertools

from aoc import Input, Solver


class Day5(Solver):
    def __init__(self) -> None:
        self.input = Input().input.replace("[", "").replace("]", "").split()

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

    def press(self, button: str, value: int) -> int:
        if button == "oct":
            return int(f"{value:o}")
        if button == "bksp":
            return int(f"{value}"[:-1] or 0)
        if "->" in button:
            a, b = button.split("->")
            return int(f"{value}".replace(a, b))
        if button[0] == "*":
            return value * int(button[1:])
        if button[0] == "/":
            return value // int(button[1:])
        return int(f"{value}{button}")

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
        result = set()
        values = [0]

        while len(values) > 0:
            value = values.pop()
            for button in self.input:
                new = self.press(button, value)

                if new not in result and new < 10000:
                    result.add(new)
                    values.append(new)

        return sum(result)


if __name__ == "__main__":
    Day5().solve()
