class Shape:
    def area(self):
        pass

class Circle(Shape):
    def area(self):
        r = 3
        print(3.14 * r * r)

class Rectangle(Shape):
    def area(self):
        l, b = 4, 5
        print(l * b)

class Triangle(Shape):
    def area(self):
        b, h = 4, 6
        print(0.5 * b * h)

for s in [Circle(), Rectangle(), Triangle()]:
    s.area()