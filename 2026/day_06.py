from math import isqrt

import networkx as nx
from aoc import Input, Solver


class Day6(Solver):
    def __init__(self) -> None:
        self.graph = self.parse_input()

    def parse_input(self):
        graph = nx.Graph()
        lines = Input().parse_as_lines()

        for line in lines:
            a, b = line.split("-")
            connections = [int(n) for n in b.split(",")]

            graph.add_edges_from([(int(a), c) for c in connections])

        return graph

    def calculate_orientation(
        self, x: tuple[int, int], y: tuple[int, int], z: tuple[int, int]
    ):
        expected_offset_y = (-18, 29)
        expected_offset_z = (9, 5)
        rotations = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

        for flip in [False, True]:
            for r in rotations:
                new_x = (
                    (x[1] * r[1], x[0] * r[0]) if flip else (x[0] * r[0], x[1] * r[1])
                )
                new_y = (
                    (y[1] * r[1], y[0] * r[0]) if flip else (y[0] * r[0], y[1] * r[1])
                )
                new_z = (
                    (z[1] * r[1], z[0] * r[0]) if flip else (z[0] * r[0], z[1] * r[1])
                )

                offset_y = self.calculate_offset(new_x, new_y)
                offset_z = self.calculate_offset(new_x, new_z)

                if offset_y == expected_offset_y and offset_z == expected_offset_z:
                    return r, flip

        return (0, 0), False

    def calculate_offset(self, a: tuple[int, int], b: tuple[int, int]):
        return b[0] - a[0], b[1] - a[1]

    def apply_orientation(
        self, light: tuple[int, int], rotation: tuple[int, int], is_flipped: bool
    ):
        rx, ry = (light[0] * rotation[0], light[1] * rotation[1])
        return (ry, rx) if is_flipped else (rx, ry)

    def solve_part_1(self):
        result = nx.center(self.graph)
        return result[0]

    def solve_part_2(self):
        side_length = isqrt(self.graph.number_of_nodes())
        grid = nx.grid_2d_graph(side_length, side_length)
        mapping = nx.vf2pp_isomorphism(self.graph, grid)

        if mapping is None:
            raise Exception("something is messed up")

        rotation, is_flipped = self.calculate_orientation(
            mapping[1], mapping[2], mapping[3]
        )

        dx, dy = (47, 30)  # light 1 position in correct orientation
        light_1 = self.apply_orientation(mapping[1], rotation, is_flipped)
        light_2026 = self.apply_orientation(mapping[2026], rotation, is_flipped)
        offset_x, offset_y = self.calculate_offset(light_1, light_2026)

        return f"{dx + offset_x},{dy + offset_y}"


if __name__ == "__main__":
    Day6().solve()
