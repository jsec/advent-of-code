from math import gcd

type Point = tuple[int, int]
type Point3D = tuple[int, int, int]


def manhattan(a: Point, b: Point) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def manhattan_3d(a: Point3D, b: Point3D) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def polygon_area(vertices: list[Point]) -> float:
    """Area of the polygon with these vertices in order, using the shoelace formula."""
    edges = zip(vertices, vertices[1:] + vertices[:1], strict=True)
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in edges)) / 2


def boundary_points(vertices: list[Point]) -> int:
    """Count of whole-number points on the edges of the polygon."""
    edges = zip(vertices, vertices[1:] + vertices[:1], strict=True)
    return sum(gcd(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in edges)


def interior_points(vertices: list[Point]) -> int:
    """Count of whole-number points strictly inside the polygon, using Pick's theorem.

    The vertices can be every point along the loop or only the corners.
    """
    return int(polygon_area(vertices) - boundary_points(vertices) / 2 + 1)


def halfway(a: Point, b: Point) -> Point:
    x = (a[0] + b[0]) // 2
    y = (a[1] + b[1]) // 2

    return (x, y)
