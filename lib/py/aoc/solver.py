from abc import ABC, abstractmethod

type Solution = int | str | float | list[int]


class Solver(ABC):
    def solve(self):
        p1 = self.solve_part_1()
        print("[PART 1] - ", p1)

        p2 = self.solve_part_2()
        print("[PART 2] - ", p2)

    @abstractmethod
    def solve_part_1(self) -> Solution:
        raise NotImplementedError

    @abstractmethod
    def solve_part_2(self) -> Solution:
        raise NotImplementedError
