from aoc import Input, Solver
from aoc.grid import Grid

left = (0, -1)
right = (0, 1)
up = (-1, 0)
down = (1, 0)

print_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


connections = {
    "-": [left, right],
    "|": [up, down],
    "F": [down, right],
    "7": [down, left],
    "L": [up, right],
    "J": [up, left],
}


class Day9(Solver):
    def __init__(self) -> None:
        grid = Grid(Input().parse_as_grid())
        grid.set(0, 0, "F")
        grid.set(0, grid.width - 1, "7")
        grid.set(grid.height - 1, 0, "L")
        grid.set(grid.height - 1, grid.width - 1, "J")

        self.grid = grid

    def solve_part_1(self) -> int:
        result = 0
        changed = 1

        while changed > 0:
            traces = self.grid.find_all(".")
            changed = 0

            for x, y in traces:
                blocked = []
                required = []
                potential_traces = []

                for direction in [left, right, down, up]:
                    dx, dy = direction
                    if not self.grid.in_bounds(x + dx, y + dy):
                        blocked.append(direction)
                        continue

                    neighbor = self.grid.at(x + dx, y + dy)

                    if neighbor == ".":
                        continue

                    if neighbor == "#":
                        blocked.append(direction)
                        continue

                    if (-dx, -dy) in connections[neighbor]:
                        required.append(direction)
                    else:
                        blocked.append(direction)

                for trace, directions in connections.items():
                    if all(r in directions for r in required) and all(
                        d not in blocked for d in directions
                    ):
                        potential_traces.append(trace)

                if len(potential_traces) == 1:
                    self.grid.set(x, y, potential_traces[0])
                    changed += 1

        for trace, time in print_times.items():
            locations = self.grid.find_all(trace)
            for x, y in locations:
                result += time * (1 + x + 1000 * y)

        return result

    def solve_part_2(self) -> int:
        return 0


if __name__ == "__main__":
    Day9().solve()
