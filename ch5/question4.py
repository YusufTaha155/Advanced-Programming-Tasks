class Vector:
  def __init__(self, x, y):
    self.x = x
    self.y = y

  def __sub__(self, other):
    return Vector(self.x - other.x, self.y - other.y)

  def __mul__(self, other):
    return self.x * other.x + self.y * other.y   # dot product

  def __repr__(self):
    return f"Vector({self.x}, {self.y})"


# Test
v1 = Vector(4, 3)
v2 = Vector(1, 1)

print("Subtraction:", v1 - v2)      # Vector(3, 2)
print("Dot Product:", v1 * v2)      # 4*1 + 3*1 = 7
