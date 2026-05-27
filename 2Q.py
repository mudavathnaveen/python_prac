# Q2: differentiate between class & object variable and constructors
class Demo:
    x = 10   # class variable

    def __init__(self, y=0):  # parameterized & non-parameterized
        self.y = y   # object variable

d1 = Demo(5)
d2 = Demo()

print(Demo.x)
print(d1.y)
print(d2.y)