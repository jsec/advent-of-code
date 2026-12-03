from aoc import Input, Solver


class Day2(Solver):
    def __init__(self) -> None:
        self.program = Input().input.strip()
        self.waypoints = ["r", "o", "y", "g", "b", "v"]

    def move(self, position: int, waypoint: str):
        waypoint_count = len(self.waypoints)

        for distance in range(1, waypoint_count + 1):
            index = (position + distance) % waypoint_count
            if self.waypoints[index] == waypoint:
                return index, distance

        return -1, waypoint_count

    def solve_part_1(self, program: str | None = None) -> int:
        if not program:
            program = self.program

        position = 0
        distance = 0

        for waypoint in program:
            position, moved = self.move(position, waypoint)
            distance += moved

        return distance

    def solve_part_2(self) -> int:
        program = ""

        for idx in range(0, -len(self.waypoints), -1):
            waypoint = self.waypoints[idx]

            program += "".join([char for char in self.program if waypoint == char])

        return self.solve_part_1(program)


if __name__ == "__main__":
    Day2().solve()
