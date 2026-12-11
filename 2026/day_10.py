from functools import cache
from heapq import heappop, heappush
from math import prod

import networkx as nx
from aoc import Input, Solver
from aoc.grid import Grid

type Point = tuple[int, int]
type PointList = list[Point]
type Heap = list[tuple[float, int, frozenset[Point]]]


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
        def move(graph: nx.Graph, robots: frozenset[Point], direction: Point):
            dx, dy = direction
            sorted_bots = sorted(
                robots, key=lambda r: r[0] * dx + r[1] * dy, reverse=True
            )
            moved = set()

            for robot in sorted_bots:
                next_move = (robot[0] + dx, robot[1] + dy)
                if graph.has_node(next_move) and next_move not in moved:
                    moved.add(next_move)
                else:
                    moved.add(robot)

            return frozenset(moved)

        def run(grid: Grid) -> int:
            graph, robots, shelters = self.build_graph(grid)
            goal = frozenset(shelters)

            # the heuristic is the current max distance of 1 robot from any shelter
            min_dist_to_shelter = nx.multi_source_dijkstra_path_length(
                graph, set(shelters)
            )

            heap: Heap = [(0, 0, frozenset(robots))]
            seen = set()

            while heap:
                _, steps, state = heappop(heap)

                if state == goal:
                    return steps
                if state in seen:
                    continue

                seen.add(state)

                for direction in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    moved = move(graph, state, direction)

                    if moved not in seen:
                        estimate = max(min_dist_to_shelter[robot] for robot in moved)
                        heappush(heap, (steps + 1 + estimate, steps + 1, moved))

            return -1

        return prod(run(grid) for grid in self.grids)


if __name__ == "__main__":
    Day10().solve()
