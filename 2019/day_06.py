import networkx as nx
from aoc import Input, Solver


class Day6(Solver):
    def __init__(self) -> None:
        g = nx.Graph()

        for orbit in Input().parse_as_lines():
            a, b = orbit.split(")")
            g.add_edge(a, b)

        self.graph = g

    def solve_part_1(self) -> int:
        nodes = [node for node in self.graph.nodes if node != "COM"]
        visited = [
            len(path) - 1
            for path in nx.all_simple_paths(self.graph, source="COM", target=nodes)
        ]

        return sum(visited)

    def solve_part_2(self):
        start = next(iter(nx.neighbors(self.graph, "YOU")))
        end = next(iter(nx.neighbors(self.graph, "SAN")))

        return nx.shortest_path_length(self.graph, start, end)


if __name__ == "__main__":
    Day6().solve()
