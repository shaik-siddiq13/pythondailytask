# Find the Highest Repeating Number
numbers = [1,2,2,3,3,3,4,5,5,5,5,6]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
highest = max(frequency,key = frequency.get)
print(highest)

numbers = [1,2,2,3,3,3,4,5,5,5,5,6]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
highest = max(frequency,key = frequency.get)
print(highest)

numbers = [1,2,2,3,3,3,4,5,5,5,5,6]
frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
highest = max(frequency,key = frequency.get)

print(highest)

numbers = [1,2,2,3,3,3,4,5,5,5,5,6]
print(set(numbers))



# functions 
# positional and Keyword 

def employee(name,age,salary):
    print(name,age,salary)
employee("siddiq",23,80000)

# *args 
def add(*args):
    print(args)
add(10,20,30,40,50)

def add(*args):
    total = 0 

    for num in args:
        total += num 
    return total 
print(add(10,20,30))

#**kwargs
def employee(**kwargs):
    print(kwargs)
employee(name = "siddiq",age = 23,salary = 80000)

def employee(**kwargs):
    for key,value in kwargs.items():
        print(key,value)
employee(name = "siddiq",
         role = "Data Engineering",
         experience = 3)

#default parameters 

def greet(name,message = "Hello"):
    print(message,name)
greet("siddiq","Good Afternoon")

# Lambda function 
square = lambda x: x * x
print(square(5))

add = lambda a,b : a + b 
print(add(10,20))

numbers = [1,2,3,4,5]

result = list(map(lambda x: x * 2, numbers))
print(result)

def function_name():
    print("I am learning")
function_name()

def function_name(language):
    print(f"I am Learning {language}")
function_name("python")
function_name("Java")

def function_name(name,language):
    print(f"My name is {name},and I am learning {language}")
function_name("siddiq","Java")
function_name("siddiq","python")

def function_name(name,language):
    print(f"My name is {name},and I am learning {language}")
function_name("Java","siddiq")
function_name("python","siddiq")

# Keyword arguments 

def function_name(name = "siddiq",language = "SQL"):
    print(f"My name is {name}, and I am learning {language}")
function_name(language = "python",name = "mahesh")
function_name(name = "bob",language="java")


# OOPS 

class BankAccount:
    def __init__(self,owner,balance = 0):
        self.owner = owner  # Instance variables for account holder's name 
        self.balance = balance   # Instance variable for account balance

    def deposit(self,amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount 
            print(f"withdrew {amount}. Remaining balance: {self.balance}")
        else:
            print("Insufficient balance!")

# ----Usage----
acc1 = BankAccount("Siddiq",5000)
acc2 = BankAccount("Bob",2000)

acc1.deposit(1500)
acc2.withdraw(1000)


class BankAccount:
    def __init__(self,owner,balance = 0):
        self.owner = owner
        self.balance = balance 

    def deposit(self,amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount 
            print(f"Withdrew {amount}. Remaining balance: {self.balance}")
        else:
            print("Insufficient balance")

acc1 = BankAccount("siddiq",5000)
acc2 = BankAccount("bob",2000)

acc1.deposit(1500)
acc2.withdraw(1000)

class BankAccount:
    def __init__(self,owner,balance = 0):
        self.owner = owner 
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount 
        print(f"Deposited {amount}. New balance {self.balance}")

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount 
            print(f"Withdrew {amount}. Remaining balance {amount}")
        else:
            print("Insufficient Balance")
acc1 = BankAccount("siddiq",5000)
acc2 = BankAccount("bob",3000)

acc1.deposit(2000)
acc2.withdraw(1000)

class Bank:
    bank_name = "National Bank" # class variable (shared by all instances)

    def __init__(self, account_holder):
        self.account_holder = account_holder

    def welcome(self):
        print(f"Welcome {self.account_holder} to {Bank.bank_name}")

customer1 = Bank("siddiq")
customer2 = Bank("bob")
customer1.welcome()
customer2.welcome()

# Changing the class variables affects all instances
Bank.bank_name = "Global Trust Bank"
customer1.welcome()
customer2.welcome()


class Bank:
    bank_name = "ABC Bank"

    def __init__(self,account_holder):
        self.account_holder = account_holder 

    def welcome(self):
        print(f"Welcome {self.account_holder} to {Bank.bank_name}")

customer1 = Bank("siddiq")
customer2 = Bank("bob")

customer1.welcome()
customer2.welcome()

Bank.bank_name = "Global Trust Bank"
customer1.welcome()
customer2.welcome()

#################################################
class Customer:
    def __init__(self, name, account_type):
        """
        Default constructor called automatically when a new object is created.
        Initializes instance variables and can perform setup logic.
        """
        self.name = name
        self.account_type = account_type
        print(f"New customer created: {self.name}, {self.account_type} account")

    # Alternative constructor: create a Customer with only name, defaulting account_type
    @classmethod
    def from_name(cls, name):
        print("Creating customer using from_name() constructor...")
        return cls(name, "Savings")

    # Another alternative constructor: create a Customer from a dictionary
    @classmethod
    def from_dict(cls, data):
        print("Creating customer using from_dict() constructor...")
        return cls(data.get("name"), data.get("account_type", "Checking"))

# --- Usage examples ---

# Normal object creation (calls __init__ directly)
c1 = Customer("Alice", "Premium")

# Alternative constructor using classmethod
c2 = Customer.from_name("Bob")

# Alternative constructor using dictionary input
customer_data = {"name": "Charlie", "account_type": "Gold"}
c3 = Customer.from_dict(customer_data)


# Abstraction 
from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):

    def start(self):
        print("Car starts with key")

class Bike(Vehicle):

    def start(self):
        print("Bike starts with self")

car = Car()
bike = Bike()

car.start()
bike.start()


from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def make_payment(self,amount):
        pass 

class CreditCardPayment(Payment):
    def make_payment(self,amount):
        print(f"Paid {amount} using Credit Card")

class UpiPayment(Payment):
    def make_payment(self,amount):
        print(f"Paid {amount} via UPI")

# payment = Payment # Error : Can't instantiate abstract class
# payment.make_payment(1000)
credit = CreditCardPayment()
upi = UpiPayment()
credit.make_payment(1000)
upi.make_payment(500)






