from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def perimeter(self):
        print("I am in shape param")

class Circle(Shape):

    def area(self):
        return "Circle area"


c1 = Circle()
print(c1.area())
