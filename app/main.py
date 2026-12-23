from __future__ import annotations
from cmath import sqrt
import math
from math import sqrt


class Vector:
    def __init__(self, x, y):
        self.x = round(x, 2)
        self.y = round(y, 2)

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other: Vector | int | float):
        if isinstance(other, Vector):
            dot_product = (self.x * other.x) + (self.y * other.y)
            return dot_product
        elif isinstance(other, int | float):
            return Vector(self.x * other, self.y * other)

    @classmethod
    def create_vector_by_two_points(cls, start_point: tuple, end_point: tuple):
        return cls(end_point[0] - start_point[0], end_point[1] - start_point[1])

    def get_length(self):
        return sqrt(self.x**2 + self.y**2)

    def get_normalized(self):
        return Vector(self.x / self.get_length(), self.y / self.get_length())

    def angle_between(self, other):
        cos = self * other / (self.get_length() * other.get_length())
        cos_degrees = round(math.degrees(math.acos(cos)))
        return cos_degrees

    def get_angle(self):
        return round(math.degrees(math.atan2(abs(self.x), self.y)))

    def rotate(self, angle):
        converted_angle = math.radians(angle) + math.atan2(self.y, self.x)
        return Vector(self.get_length() * math.cos(converted_angle),
            self.get_length() * math.sin(converted_angle))
