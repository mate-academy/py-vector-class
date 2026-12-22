from __future__ import annotations

import math


class Vector:
    def __init__(self, x: float, y: float) -> None:  # noqa: VNE001
        self.x = round(x, 2)
        self.y = round(y, 2)

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vector) -> Vector:
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other: Vector | int | float) -> Vector | float:
        if isinstance(other, Vector):
            return self.x * other.x + self.y * other.y

        return Vector(self.x * other, self.y * other)

    @classmethod
    def create_vector_by_two_points(
        cls,
        start_point: tuple[float, float],
        end_point: tuple[float, float]
    ) -> Vector:
        x_coordinate = end_point[0] - start_point[0]
        y_coordinate = end_point[1] - start_point[1]

        return cls(x_coordinate, y_coordinate)

    def get_length(self) -> float:
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def get_normalized(self) -> Vector:
        length = self.get_length()

        if length == 0:
            return Vector(0, 0)

        return Vector(self.x / length, self.y / length)

    def angle_between(self, vector: Vector) -> int:
        dot_product = self * vector

        cos_a = dot_product / (
            self.get_length() * vector.get_length()
        )

        cos_a = max(-1, min(1, cos_a))

        return round(math.degrees(math.acos(cos_a)))

    def get_angle(self) -> int:
        length = self.get_length()

        if length == 0:
            return 0

        cos_a = self.y / length

        cos_a = max(-1, min(1, cos_a))

        return round(math.degrees(math.acos(cos_a)))

    def rotate(self, degrees: int) -> Vector:
        radians = math.radians(degrees)

        x_coordinate = (
            self.x * math.cos(radians)
            - self.y * math.sin(radians)
        )

        y_coordinate = (
            self.x * math.sin(radians)
            + self.y * math.cos(radians)
        )

        return Vector(x_coordinate, y_coordinate)
