# encapsulation 

class User:

    def __init__(self,name,wallet_balance):
        self.name = name
        self.__wallet_balance = wallet_balance

    def add_money(self,amount):
        if amount > 0:
            self.__wallet_balance += amount
            print("Money added successfull")
        else:
            print("Invalid amount")

    def get_balance(self):
        return self.__wallet_balance

user = User("Siddiq",1000)

print(user.get_balance())

user.add_money(500)

print(user.get_balance())

# Abstraction

class User:

    def __init__(self,name,phone):
        self.name = name 
        self.phone = phone 

    def login(self):
        print(f"{self.name} logged in")

    def logout(self):
        print(f"{self.name} logged out")

class Customer(User):

    def place_order(self):
        print(f"{self.name} place an order")

class DeliveryPartner(User):

    def accept_order(self):
        print(f"{self.name} accepted order ")

customer = Customer("siddiq","1234567890")

customer.login()
customer.place_order()

delivery = DeliveryPartner("bob","0987654321")

delivery.login()
delivery.accept_order()


# Polymorphism 
class UPI:

    def make_payment(self,amount):
        print(f"paid ₹{amount} using UPI")

class CreditCard:

    def make_payment(self,amount):
        print(f"paid ₹{amount} using Credit Card")

class Wallet:

    def make_payment(self,amount):
        print(f"Paid ₹{amount} using wallet")

upi = UPI()
card = CreditCard()
wallet = Wallet()

upi.make_payment(500)
card.make_payment(500)
wallet.make_payment(500)

# Inheritance

class Employee:

    def __init__(self,name,employee_id):
        self.name = name 
        self.employee_id = employee_id

    def login(self):
        print(f"{self.name} logged in ")

    def logout(self):
        print(f"{self.name} logged out")

class DataEngineer(Employee):

    def build_pipeline(self):
        print(f"{self.name} is building a data pipeline")

engineer = DataEngineer("siddiq",101)
engineer.login()
engineer.build_pipeline()
engineer.logout()

#################################################


class DataPipeline:

    pipeline_name = "Customer ETL"

    def __init__(self,source):
        self.source = source

    # Instance mthod 
    def show_source(self):
        print(f"Source: {self.source}")

    # class method
    @classmethod
    def show_pipeline_name(cls):
        print(f"Pipeline: {cls.pipeline_name}")

    #static method
    @staticmethod
    def validate_file(file_name):
        return file_name.endswith(".csv")

pipeline = DataPipeline("MySQL")
pipeline.show_source()

DataPipeline.show_pipeline_name()

print(DataPipeline.validate_file("customers.csv"))

# Recursive

def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n - 1)
print(factorial(5))

names = ["siddiq","bob","mahesh"]

for index,name in enumerate(names):
    print(index,name)

names = ["siddiq","bob","mahesh"]

for index,name in enumerate(names,start = 1):
    print(index,name)


from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]

# lambda
square = lambda x: x * x

print("Square:", square(5))

# map
squares = list(map(square, numbers))
print("Squares:", squares)

# filter
even = list(filter(lambda x: x % 2 == 0, numbers))
print("Even:", even)

# reduce
total = reduce(lambda a, b: a + b, numbers)
print("Total:", total)

# enumerate
for index, value in enumerate(numbers):
    print(index, value)

# any
print("Any even:", any(x % 2 == 0 for x in numbers))

# all
print("All even:", all(x % 2 == 0 for x in numbers))

# sorted
print("Sorted:", sorted(numbers, reverse=True))

# min
print("Minimum:", min(numbers))

# max
print("Maximum:", max(numbers))

# Method overriding 
class Employee:

    def work(self):
        print("Employee is working")

class DataEngineer(Employee):

    def work(self):
        print("Data Engineer is building data pipelines")

employee = Employee()
employee.work()

engineer = DataEngineer()
engineer.work()


# Single inheritance 
class Parent:

    def show(self):
        print("This is parent")

class Child(Parent):

    def display(self):
        print("This is child")

obj = Child()
obj.show()
obj.display()

# Multiple Inheritance 
class Parent1:

    def show1(self):
        print("This is Parent1")

class Parent2:

    def show2(self):
        print("This is Parent2")

class Child(Parent1,Parent2):

    def show3(self):
        print("This is child")
obj = Child()
obj.show1()
obj.show2()
obj.show3()

# Multilevel Inheritance 
class GrandParent:

    def show1(self):
        print("This is GrandParent")

class Parent(GrandParent):

    def show2(self):
        print("This is Parent")

class Child(Parent):

    def show3(self):
        print("This is Child")

obj = Child()
obj.show1()
obj.show2()
obj.show3()


class Parent:

    def show(self):
        print("This is Parent")

class Child1(Parent):

    def show1(self):
        print("This is child1")

class Child2(Parent):

    def show2(self):
        print("This is Child2")

obj1 = Child1()
obj2 = Child2()

obj1.show()
obj1.show1()

obj2.show()
obj2.show2()


# Hybrid INheritance 
class Parent:

    def show(self):
        print("This is Parent")

class Child1(Parent):

    def show1(self):
        print("This is Child 1")

class Child2(Parent):

    def show2(self):
        print("This is Child 2")

class Child3(Child1):

    def show3(self):
        print("This is Child 3")

obj = Child3()

obj.show()
obj.show1()
obj.show3()

# Method overriding 
class Animal:
    def display(self):
        print("This is an animal")

class Dog(Animal):
    def display(self):
        print("This is a dog")

obj = Dog()
obj.display()


class Teacher:
    def introduce(self):
        print("I am a Teacher")

class Writer:
    def write(self):
        print("Writing an article")

class Author(Teacher,Writer):
    def introduce(self):
        print("I am an Author")

obj = Author()
obj.introduce()
obj.write()

# 21-08
#list comprehension 
numbers = [1,2,3,4,5]

squares = [n ** 2 for n in numbers]

print(squares)

names = ["siddiq","bob","mahsh"]

upper_names = [name.upper() for name in names]
print(upper_names)


numbers = [1,2,3,4,5]
squares = {x ** 2 for x in numbers}
print(squares)


employees = ["Alice","Bob","Siddiq"]
salaries = [50000,60000,80000]

employee_salary = {
    name:salary
    for name,salary in zip(employees, salaries)
}
print(employee_salary)

# Eception Handling 
try:
    number = int(input("Enter a number:"))
    result = 100 / number

except ValueError:
    print("Please enter a valid number")

except ZeroDivisionError:
    print("Number cannot be zero")

else:
    print("Result:",result)
finally:
    print("Execution completed")



try:
    number = int(input("Enter number: "))
    result = 100 / number

except (ValueError, ZeroDivisionError):
    print("Something went wrong")

age = -5

if age < 0:
    raise InvalidAgeError("Age cannot be negative")

###########################
class InsufficientBalanceError(Exception):
    pass

balance = 5000 
withdraw = 7000

try:
    if withdraw > balance:
        raise InsufficientBalanceError("Insufficient balance")

    balance -= withdraw 
    print("Withdrawal successful")

except InsufficientBalanceError as e:
    print("Error:",e) 


class InvalidAgeError(Exception):
    pass 

try:
    age = int(input("Enter your age:"))

    if age < 0:
        raise InvalidAgeError("Age cannot be negative")

except ValueError:
    print("Please enter a valid integer")

except InvalidAgeError as e:
    print("Error:",e)

else:
    print("Your age is:",age)
finally:
    print("Age validation completed")

##################################################################

import logging

logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

class Employee:

    def __init__(self,name,salary):
        self.name = name 
        self.salary = salary 
        logging.info(f"Employee {self.name} created")

    def display(self):
        logging.info(f"Displaying employee details for {self.name}")
        print(f"Name: {self.name}")
        print(f"Salary:{self.salary}")

employee = Employee("siddiq",80000)
employee.display()

# ENcapsulation + logging 
import logging

logging.basicConfig(
    level = logging.INFO,
    format = "%(levelname)s - %(message)s"
)

class BankAccount:
    def __init__(self,account_number,balance):
        self.account_number = account_number
        self.balance = balance

        logging.info(f"Account {self.account_number} created")

    def deposit(self,amount):

        if amount <= 0:
            logging.warning("Invalid deposit amount")
            return 

        self.__balance += amount 

        logging.info(f"{amount} deposited into account {self.account_number}")

    def withdraw(self,amount):

        if amount > self.__balance:
            logging.warning(
                f"Insufficient balance for account"
                f"{self.account_number}"
            )
            return
        self.__balance -= amount 

        logging.info(
            f"{amount} withdrawn from account"
            f"{self.account_number}"
        )
    def get_balance(self):
        logging.info("Checking account balance")
        return self.__balance

account = BankAccount("ACC101",10000)

account.deposit(5000)
account.withdraw(3000)

print("Balance:",account.get_balance())

