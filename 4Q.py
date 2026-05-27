# Q4: rectangle class to calculate area & perimeter
class Rectangle:
    def __init__(self, l, b):
        self.l = l
        self.b = b

    def area(self):
        return self.l * self.b

    def perimeter(self):
        return 2*(self.l + self.b)

    def display(self):
        print("Area:", self.area())
        print("Perimeter:", self.perimeter())

r = Rectangle(5,3)
r.display()