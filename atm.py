class ATM:

    accounts = []

    user1 = {
        "account_number": "ABC123",
        "name": "John Doe",
        "pin": "doemagic00",
        "balance": 10000
    }
    
    user2 = {
        "account_number": "XYZ789",
        "name": "Goku Smith",
        "pin": "smith0099",
        "balance": 19000
    }    
    
    user3 = {
        "account_number": "PQR456",
        "name": "Kakashi Hatake",
        "pin": "hatake007",
        "balance": 27000
    }    
    
    accounts.append(user1)
    accounts.append(user2)
    accounts.append(user3)

    def check_balance(self, account_num):
        for account in self.accounts:
            if account["account_number"] == account_num:
                return account["balance"]
        return "Account not found."
    
    def deposit(self, account_num, amount):
        for account in self.accounts:
            if account["account_number"] == account_num:
                account["balance"] += amount
                return f"Deposited {amount}. New balance: {account['balance']}"
        return "Account not found."

    def withdraw(self, account_num, amount):
        for account in self.accounts:
            if account["account_number"] == account_num:
                if account["balance"] >= amount:
                    account["balance"] -= amount
                    return f"Withdrew {amount}. New balance: {account['balance']}"
                else:
                    return "Insufficient funds."
        return "Account not found."

    def check_acc(self, account_num, pin):
        for account in self.accounts:
            if account["account_number"] == account_num and account["pin"] == pin:
                return True
        return False

    def get_acc(self, account_num):
        for account in self.accounts:
            if account["account_number"] == account_num:
                return account
        return None


obj = ATM()

print("Welcome to the ATM. Please log in.")

while True:
    account_number = input("Account number: ").strip()
    account_pin = input("PIN: ").strip()

    if obj.check_acc(account_number, account_pin):
        print(f"Login successful. Welcome, {obj.get_acc(account_number)['name']}!")

        while True:
            print("\nOptions:")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Logout")
            print("5. Exit")
            choice = input("Choose an option: ").strip()

            if choice == "1":
                balance = obj.check_balance(account_number)
                
                print(f"Your balance is: {balance}")

            elif choice == "2":
                amount = float(input("Enter amount to deposit: "))
                print(obj.deposit(account_number, amount))

            elif choice == "3":
                amount = float(input("Enter amount to withdraw: "))
                print(obj.withdraw(account_number, amount))

            elif choice == "4":
                print("You have been logged out.\n")
                break

            elif choice == "5":
                print("Thank you for using the ATM. Goodbye.")
                exit()

            else:
                print("Invalid option. Please try again.")
    else:
        print("Invalid account number or PIN. Please try again.\n")