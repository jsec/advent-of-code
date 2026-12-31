from collections.abc import Callable

from aoc import Input, Solver
from aoc.grid import Grid, neighbor_map

type SeatCounter = Callable[[Grid, int, int], int]


def count_neighbors(grid: Grid, x: int, y: int) -> int:
    return sum(grid.at(nx, ny) == "#" for nx, ny in grid.neighbors(x, y))


def count_visible(grid: Grid, x: int, y: int) -> int:
    visible = 0

    for dx, dy in neighbor_map:
        nx, ny = x + dx, y + dy

        while grid.in_bounds(nx, ny):
            seat = grid.at(nx, ny)

            if seat != ".":
                visible += seat == "#"
                break

            nx += dx
            ny += dy

    return visible


def step(original: Grid, count: SeatCounter, threshold: int):
    grid = original.copy()

    for x, row in enumerate(original.data):
        for y, seat in enumerate(row):
            if seat == ".":
                continue

            occupied = count(original, x, y)

            if seat == "L" and occupied == 0:
                grid.set(x, y, "#")
            elif seat == "#" and occupied >= threshold:
                grid.set(x, y, "L")

    return grid


def run(grid: Grid, count: SeatCounter, threshold: int):
    while True:
        updated = step(grid, count, threshold)

        if updated.data == grid.data:
            return updated.count("#")

        grid = updated


class Day11(Solver):
    def __init__(self) -> None:
        self.grid = Grid(Input().parse_as_grid())

    def solve_part_1(self) -> int:
        return run(self.grid, count_neighbors, 4)

    def solve_part_2(self) -> int:
        return run(self.grid, count_visible, 5)


if __name__ == "__main__":
    Day11().solve()
