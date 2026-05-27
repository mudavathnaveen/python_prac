# Q7: calling a class method from another class method
class A:
    def m1(self):
        print("Hello")

    def m2(self):
        self.m1()

a = A()
a.m2()