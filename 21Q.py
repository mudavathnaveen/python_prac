'''class A:
    def __init__(self):
        print("A ")

class B(A):
    def __init__(self):
        super().__init__()
        print("B ")
obj = B()
'''

class A:
    def __init__(self):
        print("A")

class B:
    def __init__(self):
        print("B")

class C(A, B):
    def __init__(self):
        super().__init__()
       # A.__init__(self)
       # B.__init__(self)
        print("C")

obj = C()
