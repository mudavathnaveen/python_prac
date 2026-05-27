# Q3: create class Student with name, roll_no, grade and display details
class Student:
    def __init__(self, name, roll, grade):
        self.name = name
        self.roll = roll
        self.grade = grade

    def display(self):
        print(self.name, self.roll, self.grade)

s1 = Student("A",1,"A")
s2 = Student("B",2,"B")
s3 = Student("C",3,"C")

s1.display()
s2.display()
s3.display()

# Q1: write a program to access class member/methods using the class object
class Student:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(self.name)

s = Student("Naveen")
s.show()