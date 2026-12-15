import math


class Vector:
    def __init__(self, x_coord: float, y_coord: float) -> None:
        self.x = round(x_coord, 2)
        self.y = round(y_coord, 2)

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vector) -> Vector:
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other: Vector | int) -> Vector | float:
        if isinstance(other, Vector):
            x_coord = self.x * other.x
            y_coord = self.y * other.y
            return x_coord + y_coord
        else:
            return Vector(self.x * other, self.y * other)

    @classmethod
    def create_vector_by_two_points(cls, start: tuple, end: tuple) -> Vector:
        return Vector(end[0] - start[0], end[1] - start[1])

    def get_length(self) -> float:
        return math.hypot(self.x, self.y)

    def get_normalized(self) -> Vector:
        length = self.get_length()
        return Vector(self.x / length, self.y / length)

    def angle_between(self, other: Vector) -> int:
        dot_product = self.x * other.x + self.y * other.y
        self_length = self.get_length()
        other_length = math.hypot(other.x, other.y)
        length_product = self_length * other_length
        cos_a = dot_product / length_product
        angle = math.degrees(math.acos(cos_a))
        return round(angle)

    def get_angle(self) -> int:
        radians = math.atan2(self.x, self.y)
        degrees = math.degrees(radians)
        return abs(round(degrees))

    def rotate(self, rotation: int) -> Vector:
        radians = math.radians(rotation)
        x_coord = self.x * math.cos(radians) - self.y * math.sin(radians)
        y_coord = self.x * math.sin(radians) + self.y * math.cos(radians)
        return Vector(round(x_coord, 2), round(y_coord, 2))
