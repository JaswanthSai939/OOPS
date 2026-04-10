from abc import ABC, abstractmethod

# Abstraction
class BankOperations(ABC):

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass


# Parent Class
class BankAccount(BankOperations):

    bank_name = "State Bank of Python"   # Class Variable

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance   # Encapsulation

    # Getter
    def get_balance(self):
        return self.__balance

    # Setter
    def set_balance(self, amount):
        if amount >= -5000:   # Allow overdraft for current account
            self.__balance = amount

    # Deposit (Method Overloading style)
    def deposit(self, amount, bonus=0):
        total = amount + bonus
        self.__balance += total
        print(f"Deposited: {total}")

    # Withdraw
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance!")

    # Static Method
    @staticmethod
    def bank_rules():
        print("\n📌 Bank Rules: Minimum balance should be maintained.")

    def display(self):
        print(f"\nBank: {BankAccount.bank_name}")
        print(f"Name: {self.name}")
        print(f"Balance: {self.__balance}")


# Savings Account
class SavingsAccount(BankAccount):

    def withdraw(self, amount):
        if amount > 10000:
            print("Limit exceeded for Savings Account!")
        else:
            super().withdraw(amount)


# Current Account
class CurrentAccount(BankAccount):

    def withdraw(self, amount):
        if self.get_balance() - amount >= -5000:
            print(f"Withdrawn with overdraft: {amount}")
            self.set_balance(self.get_balance() - amount)
        else:
            print("Overdraft limit exceeded!")


# User Input Section
print("Welcome to Bank System")

name = input("Enter your name: ")
balance = float(input("Enter initial balance: "))

print("\nSelect Account Type:")
print("1. Savings Account")
print("2. Current Account")

choice = int(input("Enter choice: "))

if choice == 1:
    account = SavingsAccount(name, balance)
elif choice == 2:
    account = CurrentAccount(name, balance)
else:
    print("Invalid choice!")
    exit()

# Show bank rules
BankAccount.bank_rules()

# Menu System
while True:
    print("\n--- MENU ---")
    print("1. Deposit")
    print("2. Deposit with Bonus")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Display Details")
    print("6. Exit")

    option = int(input("Enter option: "))

    if option == 1:
        amount = float(input("Enter amount: "))
        account.deposit(amount)

    elif option == 2:
        amount = float(input("Enter amount: "))
        bonus = float(input("Enter bonus: "))
        account.deposit(amount, bonus)

    elif option == 3:
        amount = float(input("Enter amount: "))
        account.withdraw(amount)

    elif option == 4:
        print("Current Balance:", account.get_balance())

    elif option == 5:
        account.display()

    elif option == 6:
        print("Thank you! Visit again")
        break

    else:
        print("Invalid option!")