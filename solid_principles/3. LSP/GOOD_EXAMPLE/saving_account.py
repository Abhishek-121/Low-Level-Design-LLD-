from withdrawn import Withdrawn

class SavingAccount(Withdrawn):
    def __init__(self, balance: int):
        super().__init__(balance)

    def deposit(self, amount: int):
        self.balance += amount
        print(f"Deposit the amount {amount}, current balance {self.balance} in SA.")

    def withdrawn(self, amount: int):
        if amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"Withdrawn amount, current balance {self.balance} in SA.")
