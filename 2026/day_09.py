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


Cells = dict[tuple[int, int], set[str]]


def propagate(cells: Cells, to_check: list[tuple[int, int]]) -> bool:
    while to_check:
        x, y = to_check.pop()

        for dx, dy in [left, right, down, up]:
            neighbor = (x + dx, y + dy)

            if neighbor not in cells:
                cell = (x, y)
                options = {t for t in cells[cell] if (dx, dy) not in connections[t]}
            else:
                cell = neighbor
                connects = {(dx, dy) in connections[t] for t in cells[(x, y)]}
                options = {
                    t for t in cells[cell] if ((-dx, -dy) in connections[t]) in connects
                }

            if not options:
                return False

            if options != cells[cell]:
                cells[cell] = options
                to_check.append(cell)

    return True


def has_early_loop(cells: Cells) -> bool:
    seen = set()

    for start in cells:
        if start in seen:
            continue

        cell = start
        came_from = None
        length = 0

        while len(cells[cell]) == 1:
            seen.add(cell)
            length += 1

            (trace,) = cells[cell]
            dx, dy = next(d for d in connections[trace] if d != came_from)
            cell = (cell[0] + dx, cell[1] + dy)
            came_from = (-dx, -dy)

            if cell == start:
                return length < len(cells)

    return False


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
        cells: Cells = {}
        for x, row in enumerate(self.grid.data):
            for y, value in enumerate(row):
                if value == ".":
                    cells[(x, y)] = set(connections)
                elif value != "#":
                    cells[(x, y)] = {value}

        propagate(cells, list(cells))

        while any(len(traces) > 1 for traces in cells.values()):
            changed = False

            for cell in cells:
                for trace in list(cells[cell]):
                    if len(cells[cell]) == 1:
                        break

                    attempt = cells | {cell: {trace}}
                    if propagate(attempt, [cell]) and not has_early_loop(attempt):
                        continue

                    cells[cell] = cells[cell] - {trace}
                    propagate(cells, [cell])
                    changed = True

            if not changed:
                raise Exception("you dun goofed")

        result = 0
        for (x, y), traces in cells.items():
            (trace,) = traces
            result += print_times[trace] * (1 + x + 1000 * y)

        return result


if __name__ == "__main__":
    Day9().solve()
