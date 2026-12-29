import re
from collections import defaultdict

from aoc import Input, Solver


def parse_input():
    lookup = defaultdict(list)
    mappings, module = Input().split_by_delimiter("\n\n")

    for mapping in mappings.split("\n"):
        target, replacement = mapping.split(" => ")
        lookup[target].append(replacement)

    return module, lookup


class Day19(Solver):
    def __init__(self) -> None:
        self.module, self.lookup = parse_input()

    def run(self, start=None):
        if not start:
            start = self.module

        result: set[str] = set()

        for target in self.lookup:
            replacements = self.lookup[target]
            matches = [m.span() for m in re.finditer(re.escape(target), start)]

            results = [
                start[:a] + rep + start[b:] for rep in replacements for a, b in matches
            ]

            result.update(results)

        return result

    def solve_part_1(self) -> int:
        return len(self.run())

    def solve_part_2(self) -> int:
        return 0


if __name__ == "__main__":
    Day19().solve()
