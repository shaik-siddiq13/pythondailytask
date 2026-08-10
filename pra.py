# 1.Store your name, age, and city in variables and print them.

name = "Siddiq"
age = 23
city = "Hyderabad"

print(name)
print(age)
print(city)

# 2.Create a tuple with 5 fruits and print the third fruit.

fruits = ("apple","banana","orange","pineapple","guava")
print(fruits[2])

# 3.Store marks of 3 subjects in a dictionary and print the marks of "Math".

marks = {"Math":95,"Science":82,"Social":91}
print(marks["Math"])

# 4.Write a program to store 3 integers and print their sum.

a = 10
b = 20
c = 30

sum = a + b + c
print(sum)

# 5.Create a tuple of 4 colors and print the last color. 
colors = ("blue","red","black","white")
print(colors[3])

# 6.Store employee details (name, ID, department) in a dictionary and print the department.
employee = {"name":"Siddiq","ID":123,"Department":"IT"}
print(employee["Department"])

employee = {
    "name": "Siddiq",
    "id": 101,
    "department": "Data Engineering"
}

print("Department:", employee["department"])

#7.Write a program to store a float, int, and string in variables and print their types.

a = 13.2
b = 19
c = "Siddiq"

print(type(a))
print(type(b))
print(type(c))

# 8.Check if "Python" is present in "I am learning Python programming".
text = "I am learning Python programming"
print("Python" in text)
# 9.Print only the first 5 characters of "Hello World".
text = "Hello World"
print(text[:5])
# 10.Concatenate two strings "Good" and "Morning".
str1 = "Good"
str2 = "Morning"
result = str1 +" "+ str2
print(result)
# 11.Count how many times "o" appears in "Hello World".
text = "Hello World"
print(text.count("o"))
# 12.Reverse the string "Python".
text = "Python"
print(text[::-1])
# 13.Check if a string entered by the user starts with "A".
text = input("Enter a string:")
text.startswith("A")
print("Starts with A")
# 14.Check if "apple" contains "p".
text = "apple"
print("p" in text)

# . Operators (15–21)
# 15.Take two numbers and print their sum, difference, product, and quotient.
a = 10
b = 20

sum = a + b
dif = a - b
pro = a * b
quo = a / b

print(sum)
print(dif)
print(pro)
print(quo)
# 16.Check if 25 is greater than 20 and less than 30.
print(25 > 20 and 25 < 30 ) 
# 17.Ask the user for two numbers. Print "Both are positive" if both are greater than 0, else "At least one is not positive".
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
if num1 > 0 and num2 > 0:
    print("Both are positive")
else:
    print("At least one is not positive")
# 18.Check if a number is divisible by both 2 and 3.
num = 6
if num % 2 == 0 and num % 3 == 0:
    print("Divisible by both 2 and 3")
else:
    print("Not Divisible")
# 19.Check if "a" is in "apple".
text = "apple"
print("a" in text)
# 20.Check if a number is between 1 and 100 (inclusive).
num = int(input("Enter a number:"))
if 1 <= num <= 100:
    print("Number is between 1 and 100")
else:
    print("Number is not between 1 and 100")
# 21.Compare two strings "cat" and "dog".
str1 = "cat"
str2 = "dog"
print(str1 == str2)

# Conditional Statements (22–30)
# 22.Check if a number is positive, negative, or zero.
num = int(input("Enter a number:"))
if num > 0:
    print("number is positive")
elif num < 0:
    print("number is negative")
else:
    print("zero")
# 23.Ask the user to enter their age. If age ≥ 18, print "Eligible to vote", else "Not eligible".
age = int(input("Enter a number:"))
if age>= 18:
    print("Eligible to vote")
else:
    print("Not ELigible") 
# 24.Check if a given number is even or odd.
num = 2
if num % 2 == 0:
    print("even")
else:
    print("odd")
# 25.Input a number and check if it is divisible by 5.
num = int(input("Enter a number:"))
if num % 5 == 0:
    print("Divisble by 5")
else:
    print("Not Divisible by 5")
    
# 26.Ask the user to enter a password. If it matches "admin123", print "Access Granted", else "Access Denied".
password = input("Enter a password:")
if password == "admin123":
    print("Access Granted")
else:
    print("Access Denied")
# 27.Check if a character entered by the user is a vowel or consonant.
ch = input("Enter a character:")
if ch.lower() in "aeiou":
    print("vowel")
else:
    print("consonant")
# 28.Check if a given year is a leap year.
year = 2024
if year % 400 == 0:
    print("Leap year")
else:
    print("Not a leap year") 
# 29.Ask the user for marks. Print "Grade A" if marks ≥ 90, "Grade B" if ≥ 75, "Grade C" if ≥ 50, else "Fail".
marks = int(input("Enter marks:"))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("fail")
# 30.Check if a number is odd and greater than 50.
num = int(input("Enter a number:" ))
if num % 2 != 0 and num > 50:
    print("Number is odd and greater than 50")
else:
    print("condition not satisifed")



import logging  

logging.basicConfig(level=logging.INFO)

marks = 80

logging.info("Student marks: %d", marks)

if marks >= 35:
    logging.info("Student Passed")
else:
    logging.error("Student Failed")



import logging

logging.basicConfig(level=logging.INFO)

a = 20
b = 0

try:
    result = a / b
    logging.info("Result = %f", result)
except ZeroDivisionError:
    logging.error("Cannot divide by zero")



import logging

logging.basicConfig(level=logging.INFO)

username = "admin"
password = "1234"

user = input("Enter Username: ")
pwd = input("Enter Password: ")

if user == username and pwd == password:
    logging.info("Login Successful")
else:
    logging.warning("Invalid Username or Password")


import logging

logging.basicConfig(level=logging.INFO)

try:
    with open("data.txt", "r") as file:
        content = file.read()
        logging.info("File Read Successfully")
except FileNotFoundError:
    logging.error("File Not Found")


import logging

# Configure logging
logging.basicConfig(
    filename="student.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    # Open the file
    with open("students.txt", "r") as file:
        logging.info("students.txt opened successfully.")

        # Read each line
        for line in file:
            name, marks = line.strip().split(",")

            logging.info(f"Student Name: {name}")
            logging.info(f"Marks: {marks}")

            print(f"Name: {name}, Marks: {marks}")

        logging.info("File read completed successfully.")

except FileNotFoundError:
    logging.error("students.txt file not found.")

except Exception as e:
    logging.error(f"Unexpected Error: {e}")

finally:
    logging.info("Program execution completed.")


    #################
arr = [1,0,1,0,0,1,1,1,0,1]
max_count = 0
count = 0
start = 0
max_start = 0

for i in range(len(arr)):
        
        if arr[i] == 1:
            if count == 0:
                start = i
            count += 1
            if count > max_count:
                max_count = count
                max_start = start 
        else:
            count = 0
print(arr[max_start:max_start+max_count])


################# 
# Multiply all elements

arr = [1,2,3,5,7]

result = 1

for i in arr:
    result *= i

print(result)


# print prime numbers

n = 50

for num in range(2,n+1):
    prime = True

    for i in range(2, int(num**0.5)+1):

        if num % 1 == 0:
            prime = False
            break 
    if prime:
        print(num, end=" ")


# Three sum 

arr = [1,2,4,0,8,7,-1]

target = 0

n = len(arr)

for i in range(n):
    for j in range(i+1,n):
        for k in range(j+1,n):
            if arr[i]+arr[j]+arr[k]==target:
                print(arr[i],arr[j],arr[k])

# Method overloading

class A:
    def add(self,*args):
        print(sum(args))
obj = A()
obj.add(10)
obj.add(10,20)
obj.add(10,20,30)

# print number is next number is greater 

list1 = [1,2,3,4,5,4,3,2,1]

for i in range(len(list1)-1):

    if list1[i+1]>list1[i]:
        print(list1[i])

# execute two functions concurrently

from threading import Thread 

def fun1():
    for i in range(5):
        print("Function 1")

def fun2():
    for i in range(5):
        print("Function 2")

t1 = Thread(target = fun1)

t2 = Thread(target = fun2)

t1.start()

t2.start()

t1.join()

t2.join()

# Decorator 

def decorator(func):

    def wrapper():

        print("Before Function")

        func()

        print("After Function")

    return wrapper
@decorator

def greet():

    print("Hello")
greet()


# Right After Triangle 

rows = 5

for i in range(1,rows+1):
    print("*"*i)

# Pyramid

rows = 5

for i in range(rows):

    print(" "*(rows-i-1)+"*"*(2*i+1))

#Anagram

s1 = "listen"

s2 = "silent"

if sorted(s1)==sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")


a = [1,2,3]
b = []

b = a.copy()
b[2] = 10
print(b)

print(a)

for i in range(1,5):
    print(i)

for j in range(1,5):
    print(j)

