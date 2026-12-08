from aoc import Input, Solver


class Day8(Solver):
    def __init__(self) -> None:
        self.input = Input().parse_as_lines()

    def solve_part_1(self) -> int:
        seen = set()
        result = 0
        pointer = 0

        instruction = self.input[pointer]

        while pointer not in seen:
            seen.add(pointer)
            op, value = instruction.split(" ")

            match op:
                case "nop":
                    pointer += 1
                case "acc":
                    result += int(value)
                    pointer += 1
                case "jmp":
                    pointer += int(value)

            instruction = self.input[pointer]

        return result

    def solve_part_2(self) -> int:
        return 0


if __name__ == "__main__":
    Day8().solve()
