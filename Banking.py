from abc import ABC, abstractmethod

# 🔹 Abstraction
class BankOperations(ABC):

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass


# 🔹 Parent Class (Encapsulation)
class BankAccount(BankOperations):

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} deposited successfully.")
        else:
            print("Invalid deposit!")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} withdrawn successfully.")
        else:
            print("Insufficient balance!")

    def display(self):
        print(f"\nAccount Holder: {self.name}")
        print(f"Balance: {self.__balance}")


# 🔹 Savings Account
class SavingsAccount(BankAccount):

    def withdraw(self, amount):
        if amount > 10000:
            print("Withdrawal limit exceeded for Savings Account!")
        else:
            super().withdraw(amount)


# 🔹 Current Account
class CurrentAccount(BankAccount):

    def withdraw(self, amount):
        if self.get_balance() - amount >= -5000:
            print(f"{amount} withdrawn (Overdraft allowed).")
        else:
            print("Overdraft limit exceeded!")


# 🔹 User Input Section
name = input("Enter Account Holder Name: ")
balance = float(input("Enter Initial Balance: "))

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


# 🔹 Menu-driven operations
while True:
    print("\n--- MENU ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    option = int(input("Enter option: "))

    if option == 1:
        amount = float(input("Enter amount to deposit: "))
        account.deposit(amount)

    elif option == 2:
        amount = float(input("Enter amount to withdraw: "))
        account.withdraw(amount)

    elif option == 3:
        print("Current Balance:", account.get_balance())

    elif option == 4:
        print("Thank you! Exiting...")
        break

    else:
        print("Invalid option!")