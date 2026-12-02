import math


class Vector:

    def __init__(self, coordinate_x: float | int,
                 coordinate_y: float | int) -> None:
        self.x = round(coordinate_x, 2)
        self.y = round(coordinate_y, 2)

    def __add__(self, other: "Vector") -> "Vector":
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector") -> "Vector":
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other: "float | int | Vector") -> "Vector | float| int":
        if isinstance(other, Vector):
            return self.x * other.x + self.y * other.y
        else:
            return Vector(self.x * other, self.y * other)

    @classmethod
    def create_vector_by_two_points(cls, start_point: tuple,
                                    end_point: tuple) -> "Vector":
        if start_point == (0, 0):
            return cls(end_point[0], end_point[1])
        else:
            return cls(end_point[0] - start_point[0],
                       end_point[1] - start_point[1])

    def get_length(self) -> float:
        return math.hypot(self.x, self.y)

    def get_normalized(self) -> "Vector":
        return Vector(self.x / self.get_length(), self.y / self.get_length())

    def angle_between(self, other: "Vector") -> float:
        cos_a = ((self.x * other.x + self.y * other.y)
                 / (self.get_length() * other.get_length()))
        cos_a = max(-1, min(1, cos_a))
        return round(math.degrees(math.acos(cos_a)))

    def get_angle(self) -> float:
        return round(abs(math.degrees(math.atan2(self.x, self.y))))

    def rotate(self, angle: float) -> "Vector":
        radians = math.radians(angle)
        coordinate_x = self.x * math.cos(radians) - self.y * math.sin(radians)
        coordinate_y = self.x * math.sin(radians) + self.y * math.cos(radians)
        return Vector(coordinate_x, coordinate_y)
