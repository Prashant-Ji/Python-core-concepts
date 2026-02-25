class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def show_balance(self):
        print("Balance:", self.balance)

class SavingsAccount(Account):
    def __init__(self, balance, interest_rate):
        super().__init__(balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.deposit(interest)
        print("Interest applied:", interest)
        
# Example usage
savings = SavingsAccount(1000, 5)   
savings.show_balance()  # Output: Balance: 1000
savings.apply_interest() # Output: Interest applied: 50.0
savings.show_balance()  # Output: Balance: 1050.0
