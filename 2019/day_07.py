from itertools import permutations

from aoc import Input, Solver
from intcode.vm import VM


class Day7(Solver):
    def __init__(self) -> None:
        self.program = [int(x) for x in Input().split_by_delimiter(",")]

    def solve_part_1(self) -> int:
        signals = []

        for phases in permutations(range(5)):
            output = 0

            for phase in phases:
                amp = VM(self.program, [phase, output])
                amp.run()
                output = amp.outputs[-1]

            signals.append(output)

        return max(signals)

    def solve_part_2(self) -> int:
        signals = []

        for phases in permutations(range(5, 10)):
            amps = [VM(self.program, [phase]) for phase in phases]
            output = 0

            while not amps[-1].halted:
                for amp in amps:
                    amp.add_input(output)

                    amp.run()
                    output = amp.outputs[-1]

            signals.append(output)

        return max(signals)


if __name__ == "__main__":
    Day7().solve()
