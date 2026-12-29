from aoc import Input, Solver
from aoc.grid import Grid


def set_corners(grid: Grid):
    grid.set(0, 0, "#")
    grid.set(0, grid.height - 1, "#")
    grid.set(grid.width - 1, 0, "#")
    grid.set(grid.width - 1, grid.height - 1, "#")


def step(original: Grid):
    grid = original.copy()

    for x, columns in enumerate(grid.data):
        for y, _ in enumerate(columns):
            current = original.at(x, y)
            neighbors = original.neighbors(x, y)
            lit_up = len(
                list(filter(lambda a: original.at(a[0], a[1]) == "#", neighbors))
            )

            if current == "#" and lit_up != 2 and lit_up != 3:
                grid.set(x, y, ".")

            if current == "." and lit_up == 3:
                grid.set(x, y, "#")

    return grid


class Day18(Solver):
    def __init__(self) -> None:
        self.grid = Grid(Input().parse_as_grid())

    def solve_part_1(self) -> int:
        grid = self.grid.copy()

        for _ in range(100):
            grid = step(grid)

        return grid.count("#")

    def solve_part_2(self) -> int:
        grid = self.grid.copy()

        for _ in range(100):
            set_corners(grid)
            grid = step(grid)

        set_corners(grid)

        return grid.count("#")


if __name__ == "__main__":
    Day18().solve()
