
# Encapsulation in Python

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful")

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)

account.deposit(2000)

print("Current Balance:", account.get_balance())
