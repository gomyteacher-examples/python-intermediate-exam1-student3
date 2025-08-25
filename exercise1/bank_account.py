"""
Exercise 1: Object-Oriented Programming with Properties and Magic Methods
BankAccount class implementation with proper encapsulation and operator overloading.
"""


class InsufficientFundsError(Exception):
    """Custom exception for insufficient funds."""
    pass


class BankAccount:
    """
    A bank account class with proper encapsulation and operator overloading.
    
    Attributes:
        owner (str): The account owner's name
        _balance (float): Private balance attribute
    """
    
    def __init__(self, owner: str, initial_balance: float = 0.0):
        """
        Initialize a new bank account.
        
        Args:
            owner (str): The account owner's name
            initial_balance (float): Initial balance amount
        """
        self.owner = owner
        self._balance = initial_balance
        self._transaction_log = []
    
    @property
    def balance(self) -> float:
        """Get the current balance."""
        return self._balance
    
    @balance.setter
    def balance(self, amount: float):
        """
        Set the balance with validation.
        
        Args:
            amount (float): New balance amount
            
        Raises:
            ValueError: If amount is negative
        """
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = amount
    
    def deposit(self, amount: float):
        """
        Deposit money into the account.
        
        Args:
            amount (float): Amount to deposit
            
        Raises:
            ValueError: If amount is negative or zero
        """
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self._transaction_log.append(f"Deposited ${amount:.2f}")
    
    def withdraw(self, amount: float):
        """
        Withdraw money from the account.
        
        Args:
            amount (float): Amount to withdraw
            
        Raises:
            ValueError: If amount is negative or zero
            InsufficientFundsError: If insufficient funds
        """
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise InsufficientFundsError(f"Insufficient funds. Balance: ${self._balance:.2f}")
        self._balance -= amount
        self._transaction_log.append(f"Withdrew ${amount:.2f}")
    
    def __str__(self) -> str:
        """String representation for end users."""
        return f"BankAccount(owner='{self.owner}', balance=${self._balance:.2f})"
    
    def __repr__(self) -> str:
        """String representation for developers."""
        return f"BankAccount('{self.owner}', {self._balance})"
    
    def __eq__(self, other) -> bool:
        """Check equality based on owner and balance."""
        if not isinstance(other, BankAccount):
            return False
        return self.owner == other.owner and self._balance == other._balance
    
    def __add__(self, amount: float):
        """Overload + operator for deposits."""
        if not isinstance(amount, (int, float)):
            raise TypeError("Can only add numeric values")
        self.deposit(amount)
        return self
    
    def __sub__(self, amount: float):
        """Overload - operator for withdrawals."""
        if not isinstance(amount, (int, float)):
            raise TypeError("Can only subtract numeric values")
        self.withdraw(amount)
        return self
    
    def __enter__(self):
        """Enter context manager - start transaction logging."""
        print(f"Starting transaction session for {self.owner}")
        self._transaction_log = []  # Reset log for this session
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context manager - print transaction log."""
        print(f"Transaction session ended for {self.owner}")
        if self._transaction_log:
            print("Transaction log:")
            for transaction in self._transaction_log:
                print(f"  - {transaction}")
        else:
            print("  No transactions recorded")
        print(f"Final balance: ${self._balance:.2f}")

        return False

# Example usage and testing
if __name__ == "__main__":
    # Test basic functionality
    try:
        with BankAccount("Alice", 1000) as account:
            account += 500  # deposit
            account -= 200  # withdrawal
            print(f"Current balance: ${account.balance}")  # Should print 1300
            
        # Test additional features
        acc1 = BankAccount("Bob", 500)
        acc2 = BankAccount("Bob", 500)
        print(f"Accounts equal: {acc1 == acc2}")  # Should be True
        
        print(acc1)  # Test __str__
        print(repr(acc1))  # Test __repr__
        
    except (InsufficientFundsError, ValueError) as e:
        print(f"Error: {e}")
