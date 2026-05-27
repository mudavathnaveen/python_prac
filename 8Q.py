# Q8: class method calling a global function
def msg():
    print("Global function")

class A:
    def show(self):
        msg()

a = A()
a.show()