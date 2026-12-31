from aoc import Input, Solver
from intcode.vm import VM


class Day5(Solver):
    def __init__(self) -> None:
        self.program = [int(x) for x in Input().split_by_delimiter(",")]

    def solve_part_1(self) -> int:
        vm = VM(self.program, [1])
        vm.run()
        return vm.outputs[-1]

    def solve_part_2(self) -> int:
        vm = VM(self.program, [5])
        vm.run()
        return vm.outputs[-1]


if __name__ == "__main__":
    Day5().solve()
