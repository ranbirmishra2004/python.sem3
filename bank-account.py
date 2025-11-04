# Q7: BankAccount class with deposit, withdrawal, and display methods

class BankAccount:
    def __init__(self, account_number, name, balance=0):
        """Initialize bank account with account number, name, and balance"""
        self.account_number = account_number
        self.name = name
        self.balance = balance
    
    def deposit(self, amount):
        """Deposit money into the account"""
        if amount <= 0:
            print("Error: Deposit amount must be positive!")
            return False
        self.balance += amount
        print(f"₹{amount} deposited successfully!")
        return True
    
    def withdraw(self, amount):
        """Withdraw money from the account"""
        if amount <= 0:
            print("Error: Withdrawal amount must be positive!")
            return False
        if amount > self.balance:
            print(f"Error: Insufficient balance! Available balance: ₹{self.balance}")
            return False
        self.balance -= amount
        print(f"₹{amount} withdrawn successfully!")
        return True
    
    def display_info(self):
        """Display account information"""
        print("\n" + "="*50)
        print("BANK ACCOUNT INFORMATION")
        print("="*50)
        print(f"Account Number : {self.account_number}")
        print(f"Account Holder : {self.name}")
        print(f"Current Balance: ₹{self.balance:.2f}")
        print("="*50 + "\n")

# Demo program
if __name__ == "__main__":
    # Create bank accounts
    account1 = BankAccount("ACC001", "Rajesh Kumar", 5000)
    account2 = BankAccount("ACC002", "Priya Sharma", 10000)
    
    # Display initial information
    print("Initial Account Status:")
    account1.display_info()
    
    # Perform transactions
    print("Performing Transactions:")
    account1.deposit(2000)
    account1.withdraw(1500)
    account1.withdraw(10000)  # This will fail
    account1.deposit(-500)    # This will fail
    
    # Display final information
    print("\nFinal Account Status:")
    account1.display_info()
    
    # Second account demo
    print("\nSecond Account:")
    account2.display_info()
    account2.deposit(5000)
    account2.withdraw(3000)
    account2.display_info()