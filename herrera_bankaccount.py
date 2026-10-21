class BankAccount:
    def __init__(self, name, balance, amount):
        self.name = name
        self.__balance = balance
        self.amount = amount

    def deposit(self, account):
        self.__balance = self.__balance + self.amount
        if self.amount < 0:
            print("Error! Deposit cannot be negative.")

    def withdraw(self, account):
        self.__balance = self.__balance - self.amount
        if self.amount > self.balance:
            print("Error! Withdraw cannot be more than balance.")


account = BankAccount("Ana", 1000)
account.deposit(500)
account.withdraw(300)
print(account.get_balance())



