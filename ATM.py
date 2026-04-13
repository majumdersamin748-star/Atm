class Atm:
    def __init__(self,balance=0):
        self.balance=balance
    def check_balance(self):
        return self.balance
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            return f"The balence is {self.balance} and diposited {amount}"
        return "invalid"
    def withdraw(self,amount):
        if 0<amount<=self.balance:
            self.balance-=amount
            return f"New balance is {self.balance} and withdrawed {amount}"
        return "invalid"
class atm_controller:
    def __init__(self,atm):
        self.atm=atm
    def run(self):
        while True:
            print("Welcome to the ATM!")
            print("\n1.Check Balance\n2.Deposit\n3.Withdraw\n4.Exit")
            choice=int(input("Choose an option: "))
            if choice==1:
                print("Balance",self.atm.check_balance())
            elif choice==2:
                amount=float(input("Enter amount: "))
                print("Diposit",self.atm.deposit(amount))
            elif choice==3:
                print("Withdraw",self.atm.withdraw(amount))
            elif choice==4:
                print("Thank you")
            else:
                print("Invalid")
atm=Atm(balance=1000)
controller=atm_controller(atm)
controller.run()



