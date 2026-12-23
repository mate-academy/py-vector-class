from __future__ import annotations
import math


class Vector:
    def __init__(self, x: float, y: float) -> None:
        self.x = round(x, 2)
        self.y = round(y, 2)

    def __add__(self: Vector, vector2: Vector) -> Vector:
        x = self.x + vector2.x
        y = self.y + vector2.y
        return Vector(x, y)

    def __sub__(self: Vector, vector2: Vector) -> Vector:
        x = self.x - vector2.x
        y = self.y - vector2.y
        return Vector(x, y)

    def __mul__(self: Vector, other: int | float | Vector) \
            -> Vector | float | NotImplemented:
        if isinstance(other, Vector):
            return self.x * other.x + self.y * other.y
        if isinstance(other, (int, float)):
            return Vector(self.x * other, self.y * other)
        return NotImplemented

    @classmethod
    def create_vector_by_two_points(
            cls,
            start_point: tuple[float, float],
            end_point: tuple[float, float]) -> Vector:
        x = end_point[0] - start_point[0]
        y = end_point[1] - start_point[1]
        return Vector(x, y)

    def get_length(self: Vector) -> float:
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def get_normalized(self: Vector) -> Vector:
        length = self.get_length()
        if length == 0:
            return Vector(0, 0)
        return Vector(self.x / length, self.y / length)

    def angle_between(self: Vector, vector2: Vector) -> int:
        dot_product = self * vector2
        length_product = self.get_length() * vector2.get_length()
        if length_product == 0:
            return 0
        cos_angle = dot_product / length_product
        cos_angle = max(-1.0, min(1.0, cos_angle))
        return round(math.degrees(math.acos(cos_angle)))

    def rotate(self: Vector, angle: float) -> Vector:
        rad_angle = math.radians(angle)
        cos_angle = math.cos(rad_angle)
        sin_angle = math.sin(rad_angle)
        x = self.x * cos_angle - self.y * sin_angle
        y = self.x * sin_angle + self.y * cos_angle
        return Vector(x, y)

    def get_angle(self: Vector) -> int:
        return round(math.degrees(math.atan2(abs(self.x), self.y)))

vector1 = Vector(-3, -4).rotate(233)
print(vector1.x, vector1.y)  # Output: 32.86 8.57
"""
@pytest.mark.parametrize(
    'coords_1,degrees,coords_2',
    [
        ((33, 8), 1, (32.86, 8.57)),
        ((0, 10.44), 45, (-7.38, 7.38)),
        ((-3, -4), 233, (-1.39, 4.8))
    ]
)
"""