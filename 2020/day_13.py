import math

from aoc import Input, Solver


class Day13(Solver):
    def __init__(self) -> None:
        timestamp, buses = Input().parse_as_lines()
        self.timestamp = int(timestamp)
        self.buses = buses.split(",")
        self.input = Input()

    def solve_part_1(self) -> int:
        timestamp = self.timestamp
        buses = [int(a) for a in self.buses if a != "x"]

        while True:
            for bus in buses:
                if timestamp % bus == 0:
                    return (timestamp - self.timestamp) * bus

            timestamp += 1

    def solve_part_2(self) -> int:
        timestamp = 0
        step = 1
        buses = [int(a) if a != "x" else a for a in self.buses]

        for idx, bus in enumerate(buses):
            if bus == "x":
                continue

            while (timestamp + idx) % int(bus) != 0:
                timestamp += step

            step = math.lcm(step, int(bus))

        return timestamp


if __name__ == "__main__":
    Day13().solve()
