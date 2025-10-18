import math

class Shape:
    
    def __init__(self, name, base, height):
        self._name = name
        self._base = float(base)
        self._height = float(height)

    def getName(self):
        return self._name

class Rectangle(Shape):
    
    def __init__(self, name, base, height):
        super().__init__(name, base, height)

    def getArea(self):
        return self._base * self._height

class Circle(Shape):
    
    def __init__(self, name, radius):
        super().__init__(name)
        self._radius = float(radius)

    def getArea(self):
        return math.pi * (self._radius ** 2)

class Triangle(Shape):
    
    def __init__(self, name, base, height):
        super().__init__(name, base, height)

    def getArea(self):
        return 0.5 * self._base * self._height
    
  # 1. Polymorphism
  # 2. So properties like "name" can be reused
  # 3. Already implemented in code above