'''# 🔓 PUBLIC                 # 🛡️ PROTECTED                     # 🔒 PRIVATE

class A:                      class A:                        class A:
    def __init__(self):           def __init__(self):             def __init__(self):
        self.name = "Naveen"          self._roll = 101                self.__marks = 90

obj = A()                     obj = A()                       obj = A()

print(obj.name)               print(obj._roll)                # print(obj.__marks) ❌

# output: Naveen              # output: 101                   # correct way:
                                                              print(obj._A__marks)'''+