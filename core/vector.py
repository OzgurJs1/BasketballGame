import math

class Vector2D:
    def __init__(self, x=0.0, y=0.0):
        self.x = float(x)
        self.y = float(y)

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector2D(self.x * scalar, self.y * scalar)


    def __truediv__(self, scalar):
        return Vector2D(self.x / scalar, self.y / scalar) if scalar != 0 else Vector2D()

    def length(self):
        return math.sqrt(self.x**2 + self.y**2)

    def normalize(self):
        mag = self.length()
        if mag != 0:
            return self / mag
        return Vector2D()

    def dot(self, other):
        return self.x * other.x + self.y * other.y

    def __repr__(self):
        return f"Vector2D({self.x}, {self.y})"
    
    def angle(self):
        return math.atan2(self.y, self.x)
    
    def angle_to(self, other):
        mag_prod = self.length() * other.length()
        if mag_prod == 0:
            return 0.0

        cos_theta = max(-1.0, min(1.0, self.dot(other) / mag_prod))
        angle_rad = math.acos(cos_theta)

        return math.degrees(angle_rad)