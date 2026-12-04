class Shape:
    def area(self):
        print("Undefined")  # e.g. "Undefined"

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        print("Square:", self.side * self.side)

s1 = Shape()
s2 = Square(4)  # e.g. 4
s1.area()
s2.area()  # overridden