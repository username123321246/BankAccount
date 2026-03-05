class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self):
        amount = float(input("Enter the amount you want to deposit in your bank account."))
        self.balance += amount
        return "Amount deposited succefully!"
    
    def withdraw(self):
        withdraw_amount = float(input("Enter the amount you want to withdraw."))

        if self.balance - withdraw_amount >= 0:
            self.balance -= withdraw_amount
            return "Balance withdrawl succesfull!"
        
        else:
            return "Insufficient funds."

    def view(self):
        return f"current balance: {self.balance}"

obj1 = BankAccount("George", 12000)
while True:

    choice = int(input("Press 1 to deposit amount.\n Press 2 to withdraw amount.\n Press 3 do view balance"))
    if choice == 1:
        print (obj1.deposit())

    elif choice == 2:
      print (obj1.withdraw())

    elif choice == 3:
       print (obj1.view())






