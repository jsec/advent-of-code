import math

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
        password = ""

        for i in range(self.length):
            position = self.start + 100000000000000 + i

            while position > len(self.seed):
                length = position - len(self.seed)
                step = math.isqrt(2 * length)
                total_chars = step * (step + 1) // 2
                if total_chars < length:
                    step += 1

                total_chars = ((step - 1) * step) // 2

                copy_position = length - total_chars
                position = 2 * step - copy_position

            password += self.seed[position - 1]

        return password


if __name__ == "__main__":
    Day8().solve()
