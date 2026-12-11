from functools import cache
from math import prod

import networkx as nx
from aoc import Input, Solver
from aoc.grid import Grid

type Point = tuple[int, int]
type PointList = list[Point]


class Day10(Solver):
    def __init__(self) -> None:
        self.grids = [Grid(grid) for grid in Input().parse_as_grids()]

    def build_graph(self, grid: Grid) -> tuple[nx.Graph, PointList, PointList]:
        robots = grid.find_all("@")
        shelters = grid.find_all("S")
        points = grid.find_all(".")
        paths = robots + shelters + points

        graph = nx.Graph()

        for point in paths:
            neighbors = grid.neighbors(point[0], point[1], diagonals=False)
            for n in neighbors:
                if grid.at(n[0], n[1]) != "#":
                    graph.add_edge(point, n)

        return graph, robots, shelters

    def solve_part_1(self) -> int:
        def run(grid: Grid):
            graph, robots, shelters = self.build_graph(grid)
            distances = {
                r: nx.single_source_shortest_path_length(graph, r) for r in robots
            }

            @cache
            def fewest_moves(filled_shelters: frozenset[Point]) -> int:
                if len(filled_shelters) == len(robots):
                    return 0

                reachable = distances[robots[len(filled_shelters)]]

                return min(
                    reachable.get(shelter, 999999999)
                    + fewest_moves(filled_shelters | {shelter})
                    for shelter in shelters
                    if shelter not in filled_shelters
                )

            return fewest_moves(frozenset())

        return prod(run(grid) for grid in self.grids)

    def solve_part_2(self) -> int:
        # A*
        return 0


if __name__ == "__main__":
    Day10().solve()
