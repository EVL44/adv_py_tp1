class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        self.owner = owner
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.__balance = float(initial_balance)

    @property
    def owner(self):
        return self.__owner

    @owner.setter
    def owner(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Owner name must be a non-empty string.")
        self.__owner = value.strip()

    @property
    def balance(self):
        """Read-only property for balance. We don't want a balance.setter."""
        return self.__balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        print(f"Deposited ${amount:.2f}. New balance: ${self.__balance:.2f}")

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds for this withdrawal.")
        self.__balance -= amount
        print(f"Withdrew ${amount:.2f}. New balance: ${self.__balance:.2f}")

    def transfer_to(self, other_account, amount: float):
        if not isinstance(other_account, BankAccount):
            raise TypeError("Recipient must be a valid BankAccount instance.")
        
        self.withdraw(amount)
        other_account.deposit(amount)
        print(f"Successfully transferred ${amount:.2f} to {other_account.owner}.")

acc1 = BankAccount("Abdelouahed", 500)
acc2 = BankAccount("Mohammed", 100)

acc1.deposit(200) 
acc1.transfer_to(acc2, 300) 

try:
    acc2.withdraw(1000)
except ValueError as e:
    print(f"Transaction Denied: {e}")