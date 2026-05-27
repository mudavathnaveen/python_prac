# Q12: multi-path inheritance using super()
class A:
    def show(self):
        print("Parent")

class B(A):
    def show(self):
        super().show()
        print("Child")

b = B()
b.show()