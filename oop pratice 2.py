class account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc


#debit
    def debit(self, amount):
        self.balance -= amount
        print("rs.", amount, "was debited")
    
    #cradit
    def credit(self, amount):
        self.balance += amount
        print("rs", amount, "was cradited" )

    def get_balance(self):
        return self.balance



acc1 = account(1000000, 154651)
acc1.debit(1000)
acc1.credit(500)
acc1.credit(40000)

print("Final Balance:", acc1.get_balance())