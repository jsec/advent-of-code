from itertools import combinations

from aoc import Input, Solver


class Day9(Solver):
    def __init__(self) -> None:
        self.input = [int(x) for x in Input().parse_as_lines()]

    def run(self):
        preamble = 25

        for i in range(preamble, len(self.input)):
            pairs = combinations(self.input[i - preamble : i], 2)

            if not any(sum(p) == self.input[i] for p in pairs):
                return i

        return -1

    def solve_part_1(self) -> int:
        idx = self.run()
        return self.input[idx]

    def solve_part_2(self) -> int:
        idx = self.run()
        target = self.input[idx]

        for a in range(idx):
            numbers = [self.input[a]]

            for b in range(a + 1, idx):
                numbers.append(self.input[b])
                total = sum(numbers)

                if total > target:
                    break

                if total == target:
                    return min(numbers) + max(numbers)

        return -1


if __name__ == "__main__":
    Day9().solve()
