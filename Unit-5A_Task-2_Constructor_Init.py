class Student:
    def __init__(self, name, age):  # __init__
        self.name = name
        self.age = age

    def display(self):
        print(self.name, self.age)


s1 = Student("Ravi", 21)  # e.g. "Ravi", 21
s1.display()