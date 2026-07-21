class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.acc = True
        self.clutch = True
        print("Car Started...")

car1 = Car()
car1.start()



class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    def debit(self, amount):
        self.balance -= amount
        print("RS.", amount, "was debited from your account", self.account_no)
        print("Total balance in your account is: ", self.balance)

    def credit(self, amount):
        self.balance += amount
        print("RS.", amount, "was credited to your account", self.account_no)
        print("Total balance in your account is: ", self.balance) 

acc1 = Account(10000 , 12345)
print(acc1.balance)
print(acc1.account_no)

acc1.debit(500)
acc1.credit(2350)