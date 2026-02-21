class BankAccount:
    

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance


    def deposit(self, amount):
        self.balance += amount
        print(f"₹{amount} deposited successfully.")


    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        else:
            print("Insufficient balance!")


    def display_balance(self):
        print("\n--- Account Details ---")
        print("Account Holder Name:", self.name)
        print("Account Number:", self.account_number)
        print("Current Balance: ₹", self.balance)



account1 = BankAccount("Bella", 1234567890, 5000)


account1.display_balance()
account1.deposit(2000)
account1.withdraw(1500)
account1.display_balance()