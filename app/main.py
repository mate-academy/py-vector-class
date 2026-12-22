from __future__ import annotations
import math


class Vector:
    def __init__(self, x_vector: float, y_vector: float) -> None:
        self.x = round(x_vector, 2)
        self.y = round(y_vector, 2)

    def __add__(self, other: Vector) -> Vector:
        if isinstance(other, Vector):
            new_vector = Vector(self.x + other.x, self.y + other.y)
            return new_vector
        else:
            raise TypeError("problem with summation")

    def __sub__(self, other: Vector) -> Vector:
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        else:
            raise TypeError("problem with summation")

    def __mul__(self, other: Vector | float) -> Vector | float:
        if isinstance(other, Vector):
            return ((self.x * other.x) + (self.y * other.y))
        if isinstance(other, float | int):
            return Vector((self.x * other), (self.y * other))
        else:
            raise NotImplementedError

    @classmethod
    def create_vector_by_two_points(
            cls, start_point: tuple[float, float],
            end_point: tuple[float, float]
    ) -> Vector:
        x_point = end_point[0] - start_point[0]
        y_point = end_point[1] - start_point[1]
        return cls(x_point, y_point)

    def get_length(self) -> float:
        return math.sqrt(self.x**2 + self.y**2)

    def get_normalized(self) -> Vector:
        return Vector(self.x / self.get_length(), self.y / self.get_length())

    def angle_between(self, other: Vector) -> float:
        if isinstance(other, Vector):
            scal = self * other
            lengh = self.get_length() * other.get_length()
            if lengh == 0:
                raise ZeroDivisionError
            cosinus = math.acos(scal / lengh)
            return round(math.degrees(cosinus))
        raise TypeError("problem with cosinus")

    def get_angle(self) -> float:
        return self.angle_between(Vector(0, 1))

    def rotate(self, other: float) -> Vector:
        radians = math.radians(other)
        cos_radians = math.cos(radians)
        sin_radians = math.sin(radians)
        r_x = self.x * cos_radians - self.y * sin_radians
        r_y = (self.x * sin_radians + self.y * cos_radians)
        return Vector(r_x, r_y)

