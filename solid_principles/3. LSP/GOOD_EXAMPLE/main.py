from saving_account import SavingAccount
from fixed_deposit import FixedDeposit

s = SavingAccount(1000)
s.deposit(500)
s.withdrawn(200)

fd = FixedDeposit(2000)
fd.deposit(1000)
