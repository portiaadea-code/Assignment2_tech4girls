# bank_account.py

class BankAccount:
    def __init__(self, account_holder, starting_balance):
        self.account_holder = account_holder
        self.balance = starting_balance

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit failed: Amount must be greater than zero.")
            return

        self.balance += amount
        print(f"GHS {amount:.2f} deposited successfully.")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal failed: Amount must be greater than zero.")
            return

        if amount > self.balance:
            print("Withdrawal failed: Insufficient funds.")
            return

        self.balance -= amount
        print(f"GHS {amount:.2f} withdrawn successfully.")

    # Return current balance
    def get_balance(self):
        return self.balance

    # Display account information
    def __str__(self):
        return f"Account[{self.account_holder}] | Balance: GHS {self.balance:.2f}"


# -------------------------
# Demonstration
# -------------------------

# Create two bank accounts
account1 = BankAccount("Ama Owusu", 500)
account2 = BankAccount("Kwame Mensah", 1000)

# Perform transactions
account1.deposit(250)
account1.withdraw(150)
account2.withdraw(100)

# Print account details
print()
print(account1)
print(account2)

# Attempt a withdrawal that should fail
print()
account1.withdraw(1000)