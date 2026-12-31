from aoc import Input, Solver
from intcode.vm import VM


class Day9(Solver):
    def __init__(self) -> None:
        self.program = [int(x) for x in Input().split_by_delimiter(",")]

    def solve_part_1(self):
        vm = VM(self.program, [1])
        vm.run()

        return ",".join(map(str, vm.outputs))

    def solve_part_2(self):
        vm = VM(self.program, [2])
        vm.run()

        return ",".join(map(str, vm.outputs))


if __name__ == "__main__":
    Day9().solve()
