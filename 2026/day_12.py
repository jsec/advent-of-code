import networkx as nx
from aoc import Input, Solver
from aoc.grid import Grid

type Table = dict[tuple[str, str], int]


class Day12(Solver):
    def __init__(self) -> None:
        rooms = Input().split_by_delimiter("\n\n\n")

        self.recursive: dict[str, Grid] = {}
        self.mundane: dict[str, Grid] = {}

        for room in rooms:
            header, recursive, mundane = room.strip().split("\n\n")
            name = header.split('"')[1]
            self.recursive[name] = Grid([list(row) for row in recursive.splitlines()])
            self.mundane[name] = Grid([list(row) for row in mundane.splitlines()])

    def find_doors(self, grid: Grid) -> Table:
        half = grid.width // 2
        table: Table = {}
        doors = {
            "top": (0, half),
            "bottom": (grid.height - 1, half),
            "left": (half, 0),
            "right": (half, grid.width - 1),
        }

        for start in doors:
            distances = grid.bfs([doors[start]])
            for end in doors:
                if end != start and doors[end] in distances:
                    table[(start, end)] = distances[doors[end]]

        return table

    def find_block_doors(self, names: Grid, tables: dict[str, Table]) -> Table:
        half = names.width // 2
        table: Table = {}

        doors = {
            "top": (0, half, "top"),
            "bottom": (names.height - 1, half, "bottom"),
            "left": (half, 0, "left"),
            "right": (half, names.width - 1, "right"),
        }

        graph = nx.Graph()
        graph.add_nodes_from(doors.values())
        for row in range(names.height):
            for col in range(names.width):
                for (start, end), cost in tables[names.at(row, col)].items():
                    graph.add_edge((row, col, start), (row, col, end), weight=cost)
                if row + 1 < names.height:
                    graph.add_edge(
                        (row, col, "bottom"), (row + 1, col, "top"), weight=1
                    )
                if col + 1 < names.width:
                    graph.add_edge(
                        (row, col, "right"), (row, col + 1, "left"), weight=1
                    )

        for start in doors:
            distances = nx.single_source_dijkstra_path_length(graph, doors[start])
            for end in doors:
                if end != start and doors[end] in distances:
                    table[(start, end)] = int(distances[doors[end]])

        return table

    def solve_part_1(self) -> int:
        tables = {name: self.find_doors(grid) for name, grid in self.mundane.items()}

        for _ in range(9):
            tables = {
                name: self.find_block_doors(names, tables)
                for name, names in self.recursive.items()
            }

        return tables["T"][("left", "right")]

    def solve_part_2(self) -> int:
        return 0


if __name__ == "__main__":
    Day12().solve()
