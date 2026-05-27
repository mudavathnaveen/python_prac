# Q5: Bank Account with protected & private methods
class Bank:
    def __init__(self):
        self.__balance = 2000

    def _show_balance(self):
        print(self.__balance)

    def __update_balance(self, amt):
        self.__balance += amt

    def deposit(self, amt):
        self.__update_balance(amt)

b = Bank()
b._show_balance()
b.deposit(500)
b._show_balance()