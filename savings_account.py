from bank_account import BankAccount


class SavingsAccount(BankAccount):
    def __init__(self, account_holder, starting_balance, interest_rate):
        super().__init__(account_holder, starting_balance)
        self.interest_rate = interest_rate

    # Apply interest to the current balance
    def apply_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.deposit(interest)

    # Display savings account information
    def __str__(self):
        return (f"SavingsAccount[{self.account_holder}] | "
                f"Balance: GHS {self.balance:.2f} | "
                f"Rate: {self.interest_rate}%")
        

# -------------------------
# Demonstration
# -------------------------

# Create a savings account
account = SavingsAccount("Ama Owusu", 1000, 5)

# Make two deposits
account.deposit(400)
account.deposit(100)

# Apply interest
account.apply_interest()

# Print account details
print(account)

# Make a withdrawal
account.withdraw(400)

# Print account details again
print(account)