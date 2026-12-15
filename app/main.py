import math


class Vector:
    def __init__(self, x_coord: float, y_coord: float) -> None:
        self.x = x_coord
        self.y = y_coord

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return False
        return self.x == other.x and self.y == other.y

    def __add__(self, other: object) -> "Vector":
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        if isinstance(other, (int, float)):
            return Vector(self.x + other, self.y + other)
        raise TypeError("Só pode somar Vector ou número.")

    def __sub__(self, other: object) -> "Vector":
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        if isinstance(other, (int, float)):
            return Vector(self.x - other, self.y - other)
        raise TypeError("Só pode subtrair Vector ou número.")

    def __mul__(self, other: object) -> object:
        if isinstance(other, Vector):
            return self.x * other.x + self.y * other.y
        if isinstance(other, (int, float)):
            return Vector(self.x * other, self.y * other)
        raise TypeError("Só pode multiplicar por Vector ou número.")

    @classmethod
    def create_vector_by_two_points(
        cls, start_point: tuple, end_point: tuple
    ) -> "Vector":
        """Cria um vetor do ponto inicial até o ponto final."""
        diff_x = end_point[0] - start_point[0]
        diff_y = end_point[1] - start_point[1]
        return cls(diff_x, diff_y)

    def get_length(self) -> float:
        """Retorna o comprimento do vetor."""
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def get_normalized(self) -> "Vector":
        """Retorna uma cópia normalizada do vetor."""
        length = self.get_length()
        if length == 0:
            return Vector(0, 0)
        return Vector(
            round(self.x / length, 2),
            round(self.y / length, 2),
        )

    def angle_between(self, other: "Vector") -> int:
        """Retorna o ângulo entre os vetores, em graus inteiros."""
        dot = self * other
        lengths = self.get_length() * other.get_length()
        if lengths == 0:
            return 0
        cos_a = dot / lengths
        cos_a = max(-1.0, min(1.0, cos_a))
        return round(math.degrees(math.acos(cos_a)))

    def get_angle(self) -> int:
        """Retorna o ângulo entre o vetor e o eixo X positivo."""
        return round(math.degrees(math.atan2(self.y, self.x)))

    def rotate(self, degrees: int) -> "Vector":
        """Retorna um vetor rotacionado pelo valor em graus."""
        radians = math.radians(degrees)
        cos_a = math.cos(radians)
        sin_a = math.sin(radians)
        return Vector(
            round(self.x * cos_a - self.y * sin_a, 2),
            round(self.x * sin_a + self.y * cos_a, 2),
        )
