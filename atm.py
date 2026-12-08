from account import account

class ATM:
 def __init__(self):
     self.account = account()
#------------------------------
 def login(self):
    attempts = 3
    while attempts > 0:
        try:
            pin = int(input("enter the pin code: "))
            if pin == self.account.pin:
                print("successfully login")
                return True
            else:
                attempts-= 1
                print(f"wrong pin, attempts left {attempts}")
        except ValueError :
            print("please enter only digits in your pin code")
            attempts -= 1

    else:
        print("too many attempts your account is blocked now!!")
        return False
#------------------------------------------
 def show(self):
        print("1.check balance")
        print("2.deposite money")
        print("3.withdraw money")
        print("4.change pin")
        print("5.exit")
#------------------------------------------
 def run(self):
        print("====WELCOME TO ATM=====")
#-----------------------------------------
        if self.login():
            while True:
                self.show()

               
                choice = input("enter the choice: ")
                if choice == "1":
                        self.account.check_balance()
                elif choice == "2":
                        self.account.deposite()
                elif choice == "3":
                        self.account.withdraw()
                elif choice == "4":
                        self.account.change_pin()
                elif choice == "5":
                        print("thank you for using atm!")
                        break
                else:
                        print("invalid")
                
#------------------------------------



            



    



    