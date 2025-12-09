class Shape:
  def area(self):
    raise NotImplementedError("Subclasses must implement area()")

class Circle(Shape):
  def __init__(self, radius):
    self.radius = radius

  def area(self):
    return 3.14 * self.radius * self.radius

class Rectangle(Shape):
  def __init__(self, width, height):
    self.width = width
    self.height = height

  def area(self):
    return self.width * self.height


def print_shape_area(shape: Shape):
  print(f"Area = {shape.area()}")


shapes = [
  Circle(3),
  Rectangle(4, 6)
]

for shape in shapes:
  print_shape_area(shape)
