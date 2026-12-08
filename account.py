
class account:
    def __init__(self,pin = 1234,balance = 6700):
        self.pin = pin
        self.balance = balance
#===========================================
    def check_balance(self):
        print("your current balance is : ", self.balance)
#============================================
    def deposite(self):
        try:
            amount = float(input("enter the amount of deposite: "))

            if amount <= 0:
                print("amount must be greater than zero")
                return
            self.balance += amount
            print(f"{amount} deposite suuccessfully!")
            print(f"new balance: {self.balance}")
        except ValueError:
            print("please enter valid number")
#================================================
    def withdraw(self):
        try:
          amount = float(input("enter the amount you want to withdraw: "))
          if amount <= 0:
              print("amount must be greater than 0")
              return
          elif amount > self.balance:
             print("insufficient amount")
             return 
          self.balance -= amount
          print(f"{amount} withdraw successfully")
          print(f"remaining balance: {self.balance}")
        except ValueError:
          print("please enter valid number")
#=================================================             
    def change_pin(self):
        try:
            old = int(input('enter the old pin: '))
            if old != self.pin:
                print("incorrect pin")
                return 

            new = int(input("enter the new pin: "))
            if new < 1000 or new > 9999:
                print("PIN must contain exactly 4 digits")
                return
            self.pin = new
            print("pin changed!")
        except ValueError:
            print("enter numbers only")
#==================================================
                
        

            


