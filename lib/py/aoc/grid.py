import copy
from collections import deque

neighbor_map = [(-1, -1), (-1, 1), (1, -1), (1, 1), (-1, 0), (0, -1), (0, 1), (1, 0)]


class Grid:
    height: int
    width: int
    data: list[list[str]]

    def __init__(self, data: list[list[str]]) -> None:
        self.data = data
        self.height = len(data)
        self.width = len(data[0])

    def in_bounds(self, x: int, y: int):
        if x < 0 or x >= self.height:
            return False

        return not (y < 0 or y >= self.width)

    def neighbors(self, x: int, y: int, diagonals: bool = True):
        neighbors: list[tuple[int, int]] = []

        for dx, dy in neighbor_map:
            if not diagonals and dx != 0 and dy != 0:
                continue
            if self.in_bounds(x + dx, y + dy):
                neighbors.append((x + dx, y + dy))

        return neighbors

    def at(self, x: int, y: int):
        return self.data[x][y]

    def copy(self) -> Grid:
        return Grid(copy.deepcopy(self.data))

    def set(self, x: int, y: int, value: str):
        self.data[x][y] = value

    def find(self, value: str):
        for row_idx, row in enumerate(self.data):
            for col_idx, candidate in enumerate(row):
                if candidate == value:
                    return (row_idx, col_idx)

        raise Exception("Value could not be found")

    def find_all(self, target: str):
        locations = []

        for row_idx, row in enumerate(self.data):
            for col_idx, value in enumerate(row):
                if value == target:
                    locations.append((row_idx, col_idx))

        return locations

    def print(self):
        for row in self.data:
            for column in row:
                print(f"{column}", end="")
            print()

    def count(self, value: str) -> int:
        return sum(row.count(value) for row in self.data)

    def bfs(
        self, starts: list[tuple[int, int]], wall: str = "#"
    ) -> dict[tuple[int, int], int]:
        distances = dict.fromkeys(starts, 0)
        queue = deque(starts)

        while queue:
            x, y = queue.popleft()
            for nx, ny in self.neighbors(x, y, diagonals=False):
                if self.at(nx, ny) != wall and (nx, ny) not in distances:
                    distances[(nx, ny)] = distances[(x, y)] + 1
                    queue.append((nx, ny))

        return distances
