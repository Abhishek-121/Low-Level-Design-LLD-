from account import Account
from abc import ABC, abstractmethod

class Withdrawn(Account):
    def __init__(self, balance: int):
        super().__init__(balance)

    @abstractmethod
    def withdrawn(self, amount: int):
        pass