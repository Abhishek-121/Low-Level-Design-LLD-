from abc import ABC, abstractmethod
# This is a bad example of Liskov Substitution Principle (LSP) violation.
# FixedDepositAccount should not allow withdrawals, but it inherits from BankAccount
# which requires a withdrawn method, leading to a potential runtime exception.
class BankAccount(ABC):
    def __init__(self, balance: int):
        self.balance = balance

    @abstractmethod
    def deposit(self, amount: int):
        pass

    @abstractmethod
    def withdrawn(self, amount: int):
        pass

class SavingAccount(BankAccount):
    def __init__(self, balance: int):
        super().__init__(balance)

    def deposit(self, amount):
        self.balance += amount
        print(f"Depsit the amount {amount} in SA.")

    def withdrawn(self, amount):
        self.balance -= amount
        print(f"Withdrwan the amount {amount} from SA.")

class FixedDepositAccount(BankAccount):
    def __init__(self, balance: int):
        super().__init__(balance)

    def deposit(self, amount):
        self.balance += amount
        print(f"Depsit the amount {amount} in FD.")

    def withdrawn(self, amount):    # <---- PROBLEM
        raise Exception("Withdrawn not allowed in this account.")

s = SavingAccount(1000)
s.deposit(200)
s.withdrawn(100)

d = FixedDepositAccount(2000)
d.deposit(1000)
# d.withdrawn(500) ---- Not work as it will raise an exception.
