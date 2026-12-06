import networkx as nx
from aoc import Input, Solver


class Day6(Solver):
    def __init__(self) -> None:
        self.edges = self.parse_input()

    def parse_input(self):
        edges = []
        lines = Input().parse_as_lines()

        for line in lines:
            a, b = line.split("-")
            connections = [int(n) for n in b.split(",")]
            edges.extend((int(a), c) for c in connections)

        return edges

    def solve_part_1(self) -> int:
        graph = nx.Graph()
        for u, v in self.edges:
            graph.add_edge(u, v)

        result = nx.center(graph)
        return result[0]

    def solve_part_2(self) -> int:
        return 0


if __name__ == "__main__":
    Day6().solve()
