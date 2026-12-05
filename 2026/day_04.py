from aoc import Input, Solver


class Day4(Solver):
    def __init__(self) -> None:
        self.input = Input().parse_as_lines()

    def run(self, barcode: str) -> int:
        for i in range(1, len(barcode) + 1):
            instructions: list[str | None] = [None] * i

            for j, char in enumerate(barcode):
                if char == "?":
                    continue

                idx = j % i
                seen = instructions[idx]

                if seen is not None and seen != char:
                    break

                instructions[idx] = char
            else:
                return len(instructions)

        return 0

    def solve_part_1(self) -> int:
        return sum([self.run(barcode) for barcode in self.input])

    def solve_part_2(self) -> int:
        return self.run("".join(self.input))


if __name__ == "__main__":
    Day4().solve()
