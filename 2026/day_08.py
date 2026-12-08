from aoc import Input, Solver


class Day8(Solver):
    def __init__(self) -> None:
        seed, start, length = Input().parse_as_lines()
        self.seed = seed.split(": ")[1]
        self.start = int(start.split(":")[1])
        self.length = int(length.split(":")[1])

    def solve_part_1(self) -> str:
        i = 0
        seed = self.seed

        while len(seed) < (self.start + self.length):
            added = seed[i - 1 : i + i - 1]
            seed = seed + "".join(reversed(added))
            i += 1

        return seed[self.start - 1 : self.start + self.length - 1]

    def solve_part_2(self) -> str:
        return ""


if __name__ == "__main__":
    Day8().solve()
