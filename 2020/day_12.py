from aoc import Input, Solver
from aoc.geometry import manhattan

DIRECTIONS = {
    "N": (-1, 0),
    "E": (0, 1),
    "W": (0, -1),
    "S": (1, 0),
}

RIGHT_TURNS = {
    90: {"N": "E", "E": "S", "S": "W", "W": "N"},
    180: {"N": "S", "E": "W", "W": "E", "S": "N"},
    270: {"N": "W", "E": "N", "S": "E", "W": "S"},
}

LEFT_TURNS = {
    90: {"N": "W", "W": "S", "S": "E", "E": "N"},
    180: {"N": "S", "E": "W", "W": "E", "S": "N"},
    270: {"N": "E", "E": "S", "S": "W", "W": "N"},
}


class Day12(Solver):
    def __init__(self) -> None:
        instructions: list[tuple[str, int]] = []
        lines = Input().parse_as_lines()
        for line in lines:
            action = line[0]
            amount = int(line[1:])

            instructions.append((action, amount))

        self.instructions = instructions

    def solve_part_1(self) -> int:
        position = (0, 0)
        direction = "E"

        for action, amount in self.instructions:
            match action:
                case "N" | "E" | "W" | "S":
                    delta = tuple(a * amount for a in DIRECTIONS[action])
                    position = [a + b for a, b in zip(position, delta, strict=True)]
                case "L":
                    direction = LEFT_TURNS[amount][direction]
                case "R":
                    direction = RIGHT_TURNS[amount][direction]
                case "F":
                    delta = tuple(a * amount for a in DIRECTIONS[direction])
                    position = [a + b for a, b in zip(position, delta, strict=True)]

        # pyrefly: ignore[bad-argument-type]
        return manhattan((0, 0), position)

    def solve_part_2(self) -> int:
        return 0


if __name__ == "__main__":
    Day12().solve()
