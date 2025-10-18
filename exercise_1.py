class BankAccount:

  def __init__(self, openingBalance):
    self.__balance = float(openingBalance)
  
  def deposit(self, amount):
    self.__balance += float(amount)
    print(f"You have deposited ${amount}. Your updated balance is: ${self.__balance}.")
  
  def withdraw(self, amount):
    self.__balance -= float(amount)
    print(f"You have withdrawed ${amount}. Your updated balance is: ${self.__balance}.")

  def checkBalance(self):
    print(f"You balance is: ${self.__balance}.")

person1 = BankAccount(100)
person1.checkBalance()
person1.deposit(50)
person1.withdraw(20)

# 1. Encapsulation
# 2. So that the internal state is protected, preventing accidental misuse.
# 3. Interest calculation can be added by creating another class that inherits the variables and methods of parents, whilst creating its own method to calculate interest.