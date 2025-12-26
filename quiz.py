class Bank_Account:
    def __init__(self,Account_name,Account_number,Balance):
        self.Account_name=Account_name
        self.Account_number=Account_number
        self.Balance=Balance
    def deposit(self,amount):
        self.Balance+=amount
        print(f" You Deposited:${amount}. And New Balance: {self.Balance}")
    def withdraw(self,amount):
        if amount>self.Balance:
            print("Sorry gang you don't got no money")
        else:
            self.Balance-=amount
            print(f"You Withdrew:${amount}. And New Balance: {self.Balance}")
    def check_balance(self):
        print(f"Your Balance is: ${self.Balance}")
    def Transfer(self,amount,Other_account):
        if amount>self.Balance:
            print("Insufficient funds for transfer.")
        else:
            self.Balance-=amount
            Other_account.Balance+=amount
            print(f"Transferred ${amount} to {Other_account.Account_name}. Your new balance is ${self.Balance}")
B1=Bank_Account("Emilia", 222, 5000)
B2=Bank_Account("Denzel", 333, 3000)
B3=Bank_Account("Daniel", 444, 10000)
B4=Bank_Account("Sam", 555, 7000)
B1.deposit(2000)
B2.withdraw(5000)
B3.check_balance()
B4.Transfer(3000,B2)

while True:
    print("""Press 1 to access Emil's account
          Press 2 to access Denzel's account
          Press 3 to access Daniel's account
          Press 4 to access Sam's account""")
    try:
        option=int(input("Enter your choice: "))
        if option == 1:
            print( "You are accessing Emilia's account")
            print("""Press 1 to deposit
                Press 2 to withdraw
                Press 3 to check balance
                Press 4 to Transfer
                Press 5 to exit""")
            choice=int(input("Enter your choice: "))
            if choice == 4:
                amount = int(input("Enter amount to transfer: "))
                Other_account = input("Who would you like to transfer to(Denzel, Daniel, Sam): ")
                if Other_account == "Denzel":
                    B1.Transfer(amount, B2)
                    print(f" You transferred ${amount} to Denzel. Your new balance is ${B1.Balance}")
                elif Other_account == "Daniel":
                    B1.Transfer(amount, B3)
                    print(f" You transferred ${amount} to Daniel. Your new balance is ${B1.Balance}")
                elif Other_account == "Sam":
                    B1.Transfer(amount, B4)
                    print(f" You transferred ${amount} to Sam. Your new balance is ${B1.Balance}")
                else:
                    print("Account not found.")
            elif choice == 1:
                amount=int(input("Enter amount to deposit: "))
                B1.deposit(amount)
                print(f" You Deposited:${amount}. And New Balance: {B1.Balance}")
            elif choice == 2:
                amount=int(input("Enter amount to withdraw: "))
                B1.withdraw(amount)
                print(f"You Withdrew:${amount}. And New Balance: {B1.Balance}")
            elif choice == 3:
                B1.check_balance()
                print(f"Your Balance is: ${B1.Balance}")
        elif option == 2:
            print( "You are accessing Denzel's account")
            print("""Press 1 to deposit
                Press 2 to withdraw
                Press 3 to check balance
                Press 4 to Transfer
                Press 5 to exit""")
            choice=int(input("Enter your choice: "))
            if choice == 1:
                amount=int(input("Enter amount to deposit: "))
                B2.deposit(amount)
                print(f" You Deposited:${amount}. And New Balance: {B2.Balance}")
            elif choice == 2:
                amount=int(input("Enter amount to withdraw: "))
                B2.withdraw(amount)
                print(f"You Withdrew:${amount}. And New Balance: {B2.Balance}")
            elif choice == 3:
                B2.check_balance()
                print(f"You have {B2.Balance} in your account")
            elif choice == 4:
                amount = int(input("Enter amount to transfer: "))
                Other_account = input("Who would you like to transfer to(Emilia, Daniel, Sam): ")
                if Other_account == "Emilia":
                    B2.Transfer(amount, B1)
                    print(f" You transferred ${amount} to Emilia. Your new balance is ${B2.Balance}")
                elif Other_account == "Daniel":
                    B2.Transfer(amount, B3)
                    print(f" You transferred ${amount} to Daniel. Your new balance is ${B2.Balance}")
                elif Other_account == "Sam":
                    B2.Transfer(amount, B4)
                    print(f" You transferred ${amount} to Sam. Your new balance is ${B2.Balance}")
                else:
                    print("Account not found.")
        elif option == 3:
            print( "You are accessing Daniel's account")
            print("""Press 1 to deposit
                Press 2 to withdraw
                Press 3 to check balance
                Press 4 to Transfer
                Press 5 to exit""")
            choice=int(input("Enter your choice: "))
            if choice == 1:
                amount=int(input("Enter amount to deposit: "))
                B3.deposit(amount)
                print(f" You Deposited:${amount}. And New Balance: {B3.Balance}")
            elif choice == 2:
                amount=int(input("Enter amount to withdraw: "))
                B3.withdraw(amount)
                print(f"You Withdrew:${amount}. And New Balance: {B3.Balance}")
            elif choice == 3:
                B3.check_balance()
                print(f"You have {B3.Balance} in your account")
            elif choice == 4:
                amount = int(input("Enter amount to transfer: "))
                Other_account = input("Who would you like to transfer to(Emilia, Denzel, Sam): ")
                if Other_account == "Emilia":
                    B3.Transfer(amount, B1)
                    print(f" You transferred ${amount} to Emilia. Your new balance is ${B3.Balance}")
                elif Other_account == "Denzel":
                    B3.Transfer(amount, B2)
                    print(f" You transferred ${amount} to Denzel. Your new balance is ${B3.Balance}")
                elif Other_account == "Sam":
                    B3.Transfer(amount, B4)
                    print(f" You transferred ${amount} to Sam. Your new balance is ${B3.Balance}")
                else:
                    print("Account not found.")
        elif option == 4:
            print( "You are accessing Sam's account")
            print("""Press 1 to deposit
                Press 2 to withdraw
                Press 3 to check balance
                Press 4 to Transfer
                Press 5 to exit""")
            choice=int(input("Enter your choice: "))
            if choice == 1:
                amount=int(input("Enter amount to deposit: "))
                B4.deposit(amount)
                print(f" You Deposited:${amount}. And New Balance: {B4.Balance}")
            elif choice == 2:
                amount=int(input("Enter amount to withdraw: "))
                B4.withdraw(amount)
                print(f"You Withdrew:${amount}. And New Balance: {B4.Balance}")
            elif choice == 3:
                B4.check_balance()
                print(f"You have {B4.Balance} in your account")
            elif choice == 4:
                amount = int(input("Enter amount to transfer: "))
                Other_account = input("Who would you like to transfer to(Emilia, Denzel, Daniel): ")
                if Other_account == "Emilia":
                    B4.Transfer(amount, B1)
                    print(f" You transferred ${amount} to Emilia. Your new balance is ${B4.Balance}")
                elif Other_account == "Denzel":
                    B4.Transfer(amount, B2)
                    print(f" You transferred ${amount} to Denzel. Your new balance is ${B4.Balance}")
                elif Other_account == "Daniel":
                    B4.Transfer(amount, B3)
                    print(f" You transferred ${amount} to Daniel. Your new balance is ${B4.Balance}")
                else:
                    print("Account not found.")
        elif option == 5:
            print("Exiting the banking system.")
            break
    except ValueError:
        print("Invalid input. Please enter a number corresponding to the options.")        