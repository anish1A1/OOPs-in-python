# ENCAPSULATION

"""

Encapsulation is the process of bundling data and methods inside a class and restricting direct access to data. It helps protect the object's state and allows controlled access through methods.


Encapsulation is about protecting the internal data of a class. You control
what the outside world can see and what it cannot. This prevents
accidental modification of important data.

. Data and methods that operate on that data are bundled together
inside a class
. Sensitive data is marked private so it can't be accessed directly from outside
. Access is given through controlled methods called getters and setters
. Makes code more secure and predictable
. Real life example: ATM machine you can check balance
and withdraw, but you can't access the bank's internal
system directly
"""

class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance
        
    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited: {amount}")
        
    def withdraw(self, amount):
        if  amount < self.__balance :
            self.__balance -= amount
            print(f"Withdrawn amount: {amount}")
        else:
            print("Insufficient Balance") 

    def get_balance(self):
        return self.__balance
    
    # Python Property Example (More Professional)
    # Instead of a getter method, Python often uses @property.
    @property
    def balance(self):
        return self.__balance
    
    # Its just an example
    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance ust be in positive")
        else:
            self.__balance = amount 
    
acc = Bank('anish', 1000)
print(acc.get_balance())
acc.deposit(500)
acc.withdraw(500)
print(acc.get_balance())

# With property attribute
print(acc.balance)
# acc.balance += 500
# This will give AttributeError: property 'balance' of 'Bank' object has no setter

# with setter method
acc.balance = 800
print(f" New Balance {acc.balance}")


print('\n')
# we don't want this to happen so need to keep it private
acc.__balance = -500
print(acc.__balance)
print(acc.__dict__)

# This is called Name Mangling
# Output: {'name': 'anish', '_Bank__balance': 1000, '__balance': -500}
print(acc._Bank__balance)  #This didn't changed.. (the real balance)

"""
What python Actually does:
When you write:
self.__balance = balance

Python internally stores:
self._Bank__balance = balance

So:
acc.__balance = -500
creates a new attribute called __balance.

It does not modify:
_Bank__balance
"""