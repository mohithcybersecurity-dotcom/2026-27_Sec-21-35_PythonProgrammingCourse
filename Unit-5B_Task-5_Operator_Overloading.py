class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):  # __add__
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):  # __str__
        return f"({self.x}, {self.y})"

p1 = Point(5,10 )
p2 = Point(10, 15)
print(p1 + p2)