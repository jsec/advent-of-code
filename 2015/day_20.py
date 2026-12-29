import math

from aoc import Input, Solver


def get_divisors(n: int) -> list[int]:
    divisors = []

    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            divisors.append(i)

            if n // i != i:
                divisors.append(n // i)

    return divisors


class Day20(Solver):
    def __init__(self) -> None:
        self.input = int(Input().input.strip())

    def solve_part_1(self) -> int:
        n = 1

        while True:
            count = sum(get_divisors(n) * 10)

            if count > self.input:
                break

            n += 1

        return n

    def solve_part_2(self) -> int:
        n = 1

        while True:
            divisors = list(filter(lambda x: x * 50 >= n, get_divisors(n)))
            count = sum(divisors) * 11

            if count > self.input:
                break

            n += 1

        return n


if __name__ == "__main__":
    Day20().solve()
