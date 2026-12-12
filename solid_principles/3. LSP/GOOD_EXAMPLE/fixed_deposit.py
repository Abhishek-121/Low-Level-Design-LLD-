from account import Account

class FixedDeposit(Account):
    def __init__(self, balance: int):
        super().__init__(balance)

    def deposit(self, amount: int):
        self.balance += amount
        print(f"Deposit the amount {amount}, current balance {self.balance} in FD.")
