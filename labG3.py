class Employee:
    def __init__(self, name, basic):
        self.name = name
        self.basic = basic

class SalaryEmployee(Employee):
    def salary(self):
        hra = 0.2 * self.basic
        da = 0.1 * self.basic
        gross = self.basic + hra + da
        print(self.name, gross)

e = SalaryEmployee("Naveen", 10000)
e.salary()