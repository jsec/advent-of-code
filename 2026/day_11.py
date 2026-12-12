from aoc import Input, Solver


class Day11(Solver):
    def __init__(self) -> None:
        self.input = [x.strip().split(" = ")[1] for x in Input().parse_as_lines()]

    def solve_part_1(self) -> int:
        acc = 2026
        for line in self.input:
            if "if" in line:
                line += " else acc"
            acc = eval(line)  # noqa: S307

        return acc

    def solve_part_2(self) -> int:
        ranges = [(2026, 2026)]

        for line in reversed(self.input):
            expr, _, cond = line.partition(" if ")
            left, _, right = expr.split(" ")
            op, limit = "", 0
            if cond:
                _, op, limit_text = cond.split(" ")
                limit = int(limit_text)
            new_ranges = []

            for lo, hi in ranges:
                if left == "acc":
                    before = (lo - int(right), hi - int(right))
                else:
                    before = (int(left) - hi, int(left) - lo)

                if not op:
                    new_ranges.append(before)
                elif op == "<":
                    new_ranges.append((before[0], min(before[1], limit - 1)))
                    new_ranges.append((max(lo, limit), hi))
                else:
                    new_ranges.append((max(before[0], limit + 1), before[1]))
                    new_ranges.append((lo, min(hi, limit)))

            ranges = []
            for a, b in sorted(new_ranges):
                if a > b:
                    continue
                if ranges and a <= ranges[-1][1] + 1:
                    ranges[-1] = (ranges[-1][0], max(ranges[-1][1], b))
                else:
                    ranges.append((a, b))

        return sum(b - a + 1 for a, b in ranges)


if __name__ == "__main__":
    Day11().solve()
