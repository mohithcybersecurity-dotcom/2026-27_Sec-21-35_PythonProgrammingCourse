# Parent class: holds common banking features
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance  # private attribute (starts with __)

    def deposit(self, amount):
        self.__balance = self.__balance + amount  # add deposit amount
        print(self.name, "deposited", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:  # check if enough balance is available
            self.__balance = self.__balance - amount
            print(self.name, "withdrew", amount)
        else:
            print("Insufficient balance")

    def check_balance(self):
        print(self.name, "balance:", self.__balance)  # display private balance

    # Getter method: lets child classes safely read the private balance
    def get_balance(self):
        return self.__balance  # return private balance


# Child class: inherits deposit, withdraw, and check_balance from the parent
class SavingsAccount(BankAccount):  # parent class name
    # New method only for savings accounts
    def calculate_interest(self):
        interest = self.get_balance() * 0.05  # call parent's getter method (5% interest)
        print("Interest:", interest)
        return interest


# Create a savings account and use both inherited and new methods
savi = SavingsAccount("Ravi", 6000)  # starting balance, e.g. 6000
savi.deposit(1000)                   # inherited from BankAccount
savi.calculate_interest()            # defined in SavingsAccount
savi.check_balance()                 # inherited from BankAccount