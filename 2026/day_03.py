from aoc import Input, Solver
from aoc.grid import Grid


class Day3(Solver):
    def __init__(self) -> None:
        self.input = Input().parse_as_grid()
        self.grid = Grid(self.input)
        self.trees = self.grid.find_all("#")

    def find_squares(self, part_2=False):
        tree_count = len(self.trees)
        squares = 0

        for i in range(tree_count):
            x1, y1 = self.trees[i]

            for j in range(i + 1, tree_count):
                x2, y2 = self.trees[j]

                if part_2:
                    dx = x2 - x1
                    dy = y2 - y1

                    if (x1 - dy, y1 + dx) in self.trees and (
                        x2 - dy,
                        y2 + dx,
                    ) in self.trees:
                        squares += 1

                    if (x1 + dy, y1 - dx) in self.trees and (
                        x2 + dy,
                        y2 - dx,
                    ) in self.trees:
                        squares += 1
                else:
                    if (
                        x1 != x2
                        and abs(x1 - x2) == abs(y1 - y2)
                        and (x1, y2) in self.trees
                        and (x2, y1) in self.trees
                    ):
                        squares += 1

        return squares // 4 if part_2 else squares // 2

    def solve_part_1(self) -> int:
        return self.find_squares()

    def solve_part_2(self) -> int:
        return self.find_squares(part_2=True)


if __name__ == "__main__":
    Day3().solve()
