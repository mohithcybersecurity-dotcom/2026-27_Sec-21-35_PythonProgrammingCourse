class Student:  # e.g. Student
    def greet(self):
        print("Hello from", self.name)


student = Student()  # create object
student.name = "Anu"  # e.g. "Anu"
student.age = 20  # e.g. 20
print(student.name, student.age)
student.greet()