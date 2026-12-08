from aoc import Input, Solver


class Day8(Solver):
    def __init__(self) -> None:
        self.input = Input().parse_as_lines()

    def has_loop(self, instructions: list[str]) -> tuple[bool, int]:
        seen = set()
        result = 0
        pointer = 0

        while pointer != len(instructions):
            if pointer in seen:
                return True, result

            seen.add(pointer)
            instruction = instructions[pointer]
            op, value = instruction.split(" ")

            match op:
                case "nop":
                    pointer += 1
                case "acc":
                    result += int(value)
                    pointer += 1
                case "jmp":
                    pointer += int(value)

        return False, result

    def solve_part_1(self) -> int:
        _, result = self.has_loop(self.input)
        return result

    def solve_part_2(self):
        for idx, inst in enumerate(self.input):
            instructions = self.input.copy()

            if inst.startswith("jmp"):
                instructions[idx] = inst.replace("jmp", "nop")
            if inst.startswith("nop"):
                instructions[idx] = inst.replace("nop", "jmp")

            is_loop, result = self.has_loop(instructions)

            if not is_loop:
                return result

        return None


if __name__ == "__main__":
    Day8().solve()
