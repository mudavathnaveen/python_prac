class BankAccount:
    def __init__(self, acc_no, balance):
        self.__acc_no = acc_no
        self.__balance = balance

    def deposit(self, amt):
        self.__balance += amt

    def withdraw(self, amt):
        if amt <= self.__balance:
            self.__balance -= amt

    def show_balance(self):
        print("Balance:", self.__balance)

# use
b = BankAccount(101, 1000)
b.deposit(500)
b.withdraw(200)
b.show_balance()