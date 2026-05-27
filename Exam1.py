# Q1: write a program to access class member/methods using the class object
class Student:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(self.name)

s = Student("Naveen")
s.show()