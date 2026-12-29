from __future__ import annotations
import math


class Vector:
    def __init__(self, x_coord: float | int, y_coord: float | int) -> None:
        self.x = round(x_coord, 2)
        self.y = round(y_coord, 2)

    def __str__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vector) -> Vector:
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other: Vector | float | int) -> Vector | float:
        if isinstance(other, Vector):
            return self.x * other.x + self.y * other.y
        elif isinstance(other, (int, float)):
            return Vector(round(self.x * other, 2), round(self.y * other, 2))
        else:
            return NotImplemented

    @classmethod
    def create_vector_by_two_points(cls,
                                    start_point: tuple, end_point: tuple)\
            -> Vector:
        return cls(end_point[0] - start_point[0],
                   end_point[1] - start_point[1])

    def get_length(self) -> float:
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def get_normalized(self) -> Vector:
        length = self.get_length()
        return Vector(self.x / length, self.y / length)

    def angle_between(self, other: Vector) -> int:

        cos_angle = (self * other) / (self.get_length() * other.get_length())
        return round(math.degrees(math.acos(cos_angle)))

    def get_angle(self) -> int:
        cos_angle = self.y / self.get_length()

        return round(math.degrees(math.acos(cos_angle)))

    def rotate(self, angle: int) -> Vector:
        radians_angle = math.radians(angle)
        new_x_coord = round(self.x * math.cos(radians_angle)
                            - self.y * math.sin(radians_angle), 2)
        new_y_coord = round(self.x * math.sin(radians_angle)
                            + self.y * math.cos(radians_angle), 2)
        return Vector(new_x_coord, new_y_coord)
