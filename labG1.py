class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def total(self):
        return sum(self.marks)

    def average(self):
        return self.total() / len(self.marks)

# objects
s1 = Student("Naveen", 1, [80, 90, 85])
s2 = Student("Rahul", 2, [70, 75, 80])
s3 = Student("Amit", 3, [60, 65, 70])

for s in [s1, s2, s3]:
    print(s.name, s.roll, s.total(), s.average())