from itertools import groupby, pairwise

from aoc import Input, Solver


class Day4(Solver):
    def __init__(self) -> None:
        self.start, self.end = [int(x) for x in Input().split_by_delimiter("-")]

    def validate(self, password: str, part_2=False) -> bool:
        has_repeat = False

        for a, b in pairwise(password):
            if a == b:
                has_repeat = True
            if a > b:
                return False

        if part_2:
            return any(len(list(group)) == 2 for _, group in groupby(password))

        return has_repeat

    def solve_part_1(self) -> int:
        result = 0

        for password in range(self.start, self.end + 1):
            if self.validate(str(password)):
                result += 1

        return result

    def solve_part_2(self) -> int:
        result = 0

        for password in range(self.start, self.end + 1):
            if self.validate(str(password), part_2=True):
                result += 1

        return result


if __name__ == "__main__":
    Day4().solve()
