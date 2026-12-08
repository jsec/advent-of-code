from dataclasses import dataclass

import networkx as nx
from aoc import Input, Solver


@dataclass()
class Bag:
    color: str
    children: list[str]


class Day7(Solver):
    def __init__(self) -> None:
        self.graph = self.parse_input()

    def parse_input(self):
        lines = Input().parse_as_lines()
        edges = []

        for line in lines:
            parent, children = line.split(" contain ")
            parent = parent.replace(" bags", "")
            for child in children.split(", "):
                if "no other bags" not in child:
                    count, style, color, _ = child.split(" ")
                    name = f"{style} {color}"
                    edges.append((parent, name, int(count)))

        graph = nx.DiGraph()
        graph.add_weighted_edges_from(edges)
        return graph

    def solve_part_1(self) -> int:
        result = list(nx.ancestors(self.graph, "shiny gold"))
        return len(result)

    def solve_part_2(self):
        def count(bag: str):
            result = 0

            for name, meta in self.graph[bag].items():
                result += meta["weight"] + (meta["weight"] * count(name))

            return result

        return count("shiny gold")


if __name__ == "__main__":
    Day7().solve()
