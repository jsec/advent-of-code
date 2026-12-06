import string

from aoc import Input, Solver


class Day6(Solver):
    def __init__(self) -> None:
        groups = Input().split_by_delimiter("\n\n")
        self.groups = [group.split() for group in groups]
        self.questions = list(set(string.ascii_lowercase))

    def solve_part_1(self) -> int:
        result = 0

        for group in self.groups:
            count = set()

            for person in group:
                for answer in person:
                    if answer not in count:
                        count.add(answer)

            result += len(count)

        return result

    def solve_part_2(self) -> int:
        result = 0

        for group in self.groups:
            answered = list(set(self.questions).intersection(*group))
            result += len(answered)

        return result


if __name__ == "__main__":
    Day6().solve()
