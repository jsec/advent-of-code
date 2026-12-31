import itertools

from aoc import Input, Solver
from intcode.vm import VM


class Day2(Solver):
    def __init__(self) -> None:
        self.program = [int(x) for x in Input().split_by_delimiter(",")]

    def solve_part_1(self) -> int:
        vm = VM(self.program, [])
        vm.set(1, 12)
        vm.set(2, 2)
        vm.run()

        return vm.read(0)

    def solve_part_2(self) -> int:
        combos = itertools.product(range(100), repeat=2)

        for a, b in combos:
            vm = VM(self.program, [])
            vm.set(1, a)
            vm.set(2, b)
            vm.run()

            if vm.read(0) == 19690720:
                return 100 * a + b

        return -1


if __name__ == "__main__":
    Day2().solve()
