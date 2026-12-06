import re

from aoc import Input, Solver

REQUIRED = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}
EYE_COLORS = {"amb", "blu", "brn", "gry", "grn", "hzl", "oth"}


class Day4(Solver):
    def __init__(self) -> None:
        self.input = [
            dict(field.split(":") for field in passport.split())
            for passport in Input().split_by_delimiter("\n\n")
        ]

    def is_valid(self, passport: dict[str, str]) -> bool:
        if not passport.keys() >= REQUIRED:
            return False

        height = re.fullmatch(r"(\d+)(cm|in)", passport["hgt"])
        if height is None:
            return False

        value, unit = int(height[1]), height[2]

        return (
            1920 <= int(passport["byr"]) <= 2002
            and 2010 <= int(passport["iyr"]) <= 2020
            and 2020 <= int(passport["eyr"]) <= 2030
            and (
                (unit == "cm" and 150 <= value <= 193)
                or (unit == "in" and 59 <= value <= 76)
            )
            and len(passport["hcl"]) == 7
            and passport["hcl"][0] == "#"
            and passport["ecl"] in EYE_COLORS
            and len(passport["pid"]) == 9
            and passport["pid"].isdigit()
        )

    def solve_part_1(self) -> int:
        return sum(passport.keys() >= REQUIRED for passport in self.input)

    def solve_part_2(self) -> int:
        return sum(self.is_valid(passport) for passport in self.input)


if __name__ == "__main__":
    Day4().solve()
