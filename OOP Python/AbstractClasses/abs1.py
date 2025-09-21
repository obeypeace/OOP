"""
abc's are used to ensure a group of classes implement the same behaviour

using @abstractmethod for a method in a super/parent class is just like saying:
- every class that inherits from the parent class must have that method
"""

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
 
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
 
 
shapes = [Circle(10), Rectangle(5, 7)]
for shape in shapes:
    print(f"The area is {shape.area()}")

