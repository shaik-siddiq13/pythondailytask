name = "siddiq"
age = 23
city = "Hyderabad"

print(name)
print(age)
print(city)

# Create a tuple with 5 fruits and print the third fruit.

fruits = ("apple","banana","cherry","date","mango")
print(fruits[2])

# Store marks of 3 subjects in a dictionary and print the marks of "Math".

marks = {"Math":78,"Science":90,"English":67}
print(marks["Math"])


# Write a program to store 3 integers and print their sum.

a = 10
b = 20
c = 30
sum = a+b+c

print(sum)

#Create a tuple of 4 colors and print the last color.

colors = ("red","blue","green","yellow")
print(colors[3])

#Store employee details (name, ID, department) in a dictionary and print the department.

employee = {"name": "john", "ID": 1234, "department": "IT"}
print(employee["department"])


# Write a program to store a float, int, and string in variables and print their types.

float_var = 3.14
int_var = 10
string_var = "SIddiq"

print(type(float_var))
print(type(int_var))
print(type(string_var))


# Check if "Python" is present in "I am learning Python programming".

text = "I am learning Python programming"
if "Python" in text:
    print("Python is present")
else:
    print("Python is not present")

# Print only the first 5 characters of "Hello World".

text = "Hello World"
print(text[:5])

# Concatenate two strings "Good" and "Morning".

str1 = "Good"
str2 = "Morning"
res = str1 + " "+ str2
print(res)

# Count how many times "o" appears in "Hello World".

text = "Hello World"
count = text.count("o")
print(count)

# Reverse the string "Python".

text = "Python"
print(text[::-1])

# Check if a string entered by the user starts with "A".

user = input("Enter a string:")
if user.startswith("A"):
    print("The string starts with A")

# Check if "apple" contains "p". 

text = "apple"
if "p" in text:
    print("Yes")
else:
    print("NO")

# Check if "Python" is present in "I am learning Python programming".

text = "I am learning Python programming"
if "Python" in text:
    print("Python is present")
else:
    print("Python is not present")

# Print only the first 5 characters of "Hello World".

text = "Hello World"
print(text[:5])

# Concatenate two strings "Good" and "Morning".

string1 = "Good"
string2 = "Morning"
result = string1 + " "+ string2
print(result)


# Count how many times "o" appears in "Hello World".

text = "Hello World"
count = text.count("o")
print(count)

# Reverse the string "Python".

text = "Python"
print(text[::-1])

# Check if a string entered by the user starts with "A".

user = input("Enter a string:")
if user.startswith("A"):
    print("The string starts with A")

# Check if "apple" contains "p".

text = "apple"
if "p" in text:
    print("Yes") 


#  Operators (15–21)
# Take two numbers and print their sum, difference, product, and quotient.

a = 10
b = 20 

sum = a + b
dif = a - b
prod = a * b
quo = a / b

print(sum)
print(dif)
print(prod)
print(quo)

# Check if 25 is greater than 20 and less than 30.

num = 25

if num > 20 and num < 30:
    print("25 is greater than 20 and less than 30")

# Ask the user for two numbers. Print "Both are positive" if both are greater than 0, else "At least one is not positive".

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))

if num1 > 0 and num2 > 0:
    print("Both are positive")
else:
    print("At least one is not positive")


# Check if a number is divisible by both 2 and 3.

num = int(input("enter a number:"))
if num % 2 == 0 and num % 3 == 0:
    print("The number is divisible by both 2 and 3")
else:
    print("The number is not divisible by both 2 and 3")

# Check if "a" is in "apple".

text = "apple"
if "a" in text:
    print("Yes")
else:
    print("No") 

# Check if a number is between 1 and 100 (inclusive).

num = int(input("Enter a number:"))
if num >= 1 and num <= 100:
    print("The number is between 1 and 100")
else:
    print("The number is not between 1 and 100")

# Compare two strings "cat" and "dog".

str1 = "cat"
str2 = "dog"

if str1 == str2:
    print("The strings are equal")
else:
    print("The strings are not equal")

# D. Conditional Statements (22–30)
# Check if a number is positive, negative, or zero.

num = int(input("Enter a number:"))
if num > 0:
    print("The number is positive")
elif num < 0:
    print("The number is negative")
else:
    print("The number is zero")

# Ask the user to enter their age. If age ≥ 18, print "Eligible to vote", else "Not eligible".

age = int(input("Enter your age:"))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

# Check if a given number is even or odd.
 
num = int(input("enter a number:"))
if num % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")

# Input a number and check if it is divisible by 5. 

num = int(input("enter a number:"))
if num % 5 == 0:
    print("The number is divisible by 5")
else:
    print("The number is not divisible by 5")

# Ask the user to enter a password. If it matches "admin123", print "Access Granted", else "Access Denied".

password = input("Enter your password:")
if password == "admin123":
    print("Access Granted")
else:
    print("Access Denied")

#Check if a character entered by the user is a vowel or consonant.

char = input("Enter a character:")
if char in "aeiouAEIOU":
    print("The character is a vowel")
else:
    print("The character is a consonant")

# Check if a given year is a leap year.

year = int(input("Enter a year:"))

if (year % 4 == 0 and year % 100 != 0):
    print("The year is a leap year")
else:
    print("The year is not a leap year")

# Ask the user for marks. Print "Grade A" if marks ≥ 90, "Grade B" if ≥ 75, "Grade C" if ≥ 50, else "Fail". 

marks = int(input("Enter your marks:"))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

# Check if a number is odd and greater than 50. 

num = int(input("Enter a number:"))
if num % 2 == 1 and num > 50:
    print("The number is odd and greater than 50")
else:
    print("The number is not odd and greater than 50")

# Create a tuple with 6 numbers. Print the largest and smallest number.

numbers = (10, 20, 30, 40, 50)
print("largest:",max(numbers))
print("smallest:",min(numbers))


# Check if 50 exists in (10, 20, 30, 40, 50, 60).

numbers = (10, 20, 30, 40, 50, 60)
if 50 in numbers:
    print("50 exists in the tuple")
else:
    print("50 does not exist in the tuple")

# Store 5 colors in a tuple. Ask the user to enter a color name. Check if it exists. 

colors = ("red", "blue", "green", "yellow", "orange")
user_color = input("Enter a color name:")
if user_color in colors:
    print("The color exists in the tuple")
else:
    print("The color does not exist in the tuple")

#Print the length of a tuple (1, 2, 3, 4, 5).

numbers = (1,2,3,4,5)

print(len(numbers))

# Create a tuple with 4 strings. Print them one by one using indexing. 

strings = ("apple", "banana", "cherry", "date")

print(strings[0])
print(strings[1])
print(strings[2])
print(strings[3])

# Create a dictionary with 3 countries as keys and their capitals as values. Print the capital of "India". 

countries = {"India": "New Delhi", "USA": "Washington D.C.", "UK": "London"}

print(countries["India"])


# Add a new country-capital pair to an existing dictionary. 

countries = {"India": "New Delhi", "USA": "Washington D.C.", "UK": "London"}

countries["France"] = "Paris"
print(countries)

# Given a dictionary of student marks, check if "Anita" is present as a key. If yes, print her marks. 

students_marks = {"Anita": 85, "Rahul": 90, "Priya": 70}
if "Anita" in students_marks:
    print("Anita's marks:", students_marks["Anita"])

# Create a dictionary with usernames and passwords. Ask the user to enter a username and password. If both match, print "Login Successful", else "Login Failed".

user_credentials = {"user1": "pass1","user2": "pass2","user3": "pass3"}

username = input("Enter_username:")
password = input("Enter_password:")

if username in user_credentials and user_credentials[username] == password:
    print("Login Successful")
else:
    print("Login Failed")

# Print all keys of a dictionary. 

students_marks = {"Anita": 85, "Rahul": 90, "Priya": 70}

print(students_marks.keys())

# Create a dictionary with 3 items and their prices. Ask the user to enter an item name. Print the price if it exists, else "Item not found".

item_prices = {"apple":1.5, "banana":0.5, "cherry":2.0}
item_name = input("Enter an item name:")
if item_name in item_prices:
    print("Price:", item_prices[item_name])
else:
    print("Item not found")

# . Lists (42–61)
# Create a list of 5 numbers and print the first and last elements.

numbers = [10,20,30,40,50]
print("First element:",numbers[0])
print("Last element:",numbers[-1])

# Add a new element to a list.

numbers = [10,20,30,40,50]
numbers.append(60)
print(numbers)

# Remove an element from a list.

numbers = [10,20,30,40,50,60]
numbers.remove(60)
print(numbers)

# Create a list of 4 colors and print its length.

colors = ["red", "blue", "green", "yellow"]
print(len(colors))

# Check if "red" exists in a list of colors.

colors = ["red", "blue", "green", "yellow"]
if "red" in colors:
    print("red exists in the list")

# Print the second to fourth elements of a list.
numbers =  [10,20,30,40,50]
print(numbers[1:4])

# Print the last 3 elements of a list. 

numbers = [10,20,30,40,50]
print(numbers[-3:])

# Store 5 names in a list and print the name at index 2. 

names = ["Alice", "Bob", "Charlie", "David", "Eva"]
print(names[2])

# Reverse a list.
numbers = [10,20,30,40,50]
numbers.reverse()
print(numbers)

# Replace the second element of a list with "Python". 
numbers = [10,20,30,40,50]
numbers[1] = "Python"
print(numbers)

# Create a list of 5 numbers. Check if a number entered by the user exists in the list.

numbers = [10,20,30,40,50]
user_number = int(input("Enter a number:"))
if user_number in numbers:
    print("The number exists in the list")

# Store 5 subjects in a list. Ask the user to enter a subject name. If it exists, print "Found", else "Not Found".

subjects = ["Math", "Science", "English", "History", "Geography"]
user_subject = input("Enter a subject name:")
if user_subject in subjects:
    print("Found")
else:
    print("Not Found")

# Create a list of marks. If the average is ≥ 50, print "Pass", else "Fail". 

marks = [60, 70, 80, 90, 100]
average = sum(marks)/len(marks)
if average >= 50:
    print("Pass")
else:
    print("Fail")

# Check if the first and last elements of a list are equal.
numbers = [10,20,30,40,10]
if numbers[0] == numbers[-1]:
    print("The first and last elements are equal")
else:
    print("The first and last elements are not equal")

# Create a list of strings. Print "Contains Python" if "Python" is in the list. 

strings = ["Java", "C++", "Python", "JavaScript"]
if "Python" in strings:
    print("Contains Python")

# Create a list of 5 numbers. Print the largest and smallest numbers.  
numbers = [10, 20, 30, 40, 50]
print("Largest:",max(numbers))
print("Smallest:",min(numbers))

# Count how many times "apple" appears in a list. 
count_list = ["apple", "banana", "apple", "cherry", "apple"]
count = count_list.count("apple")
print(count)

# Store 5 numbers in a list. Print only the even numbers. 

numbers = [10, 15, 20, 25, 30]
even_numbers = [num for num in numbers if num % 2 == 0]
print(even_numbers)

# Check if a list is empty. 
numbers = []
if not numbers:
    print("The list is empty")
else:
    print("The list is not empty")

# Create a list of 5 numbers. If all numbers are positive, print "All Positive", else "Contains Negative".

numbers = [10, 20, 30, 40, 50]
if all(num > 0 for num in numbers):
    print("All Positive")
else:
    print("Contains Negative")

#. Mixed Concept Questions (62–70)
# Store 5 numbers in a tuple. Check if the number 10 is present.

numbers = (5,10,15,20,25)
if 10 in numbers:
    print("10 is present in the tuple")
else:
    print("10 is not present in the tuple")

# Create a dictionary with student names as keys and marks as values. Check if "Rahul" is in the dictionary.
students = {"Alice": 80, "Bob": 90, "Charlie": 75, "David": 85, "Rahul": 95}
if "Rahul" in students:
    print("Rahul is present in the dictionary")

# Take a string input and check if it contains "Python".

text = input("Enter a string")
if "Python" in text:
    print("The string contains Python")

# Ask the user for two numbers. Print "Equal" if they are equal, "First is greater" if the first is larger, else "Second is greater".

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
if num1 == num2:
    print("Equal")
elif num1 > num2:
    print("First is greater")
else:
    print("Second is greater")

# Check if a number is divisible by 2 OR 5. 

num = int(input("Enter a number:"))
if num % 2 == 0 or num % 5 == 0:
    print("The number is divisible by 2 or 5")
else:
    print("The number is not divisible by 2 or 5")

# Create a dictionary with 3 employees and their salaries. Print the salary of the employee with the highest pay.
employees = {"Alice": 50000, "Bob": 60000, "Charlie": 55000}
highest_employee = max(employees,key=employees.get)
print(highest_employee)
print(employees[highest_employee])

# Check if a string entered by the user contains both "a" and "b".

text = input("Enter a string:")

if "a" in text and "b" in text:
    print("user contains both a and b")
else:
    print("user not contains both a and b")

# Store 5 subjects in a tuple. Ask the user to enter a subject name. If it exists, print "Subject Found", else "Not Found".

subjects = ("Math","Python","Sql","AWS","Pyspark")
subject = input("Enter a subject name:")

if subject in subjects:
    print("Subject Found")
else:
    print("Not Found")

# Check if a number entered by the user is both even and between 10 and 50.

num = int(input("Enter a number: "))

if num % 2 == 0 and 10 <= num <= 50:
    print("The number is even and between 10 and 50.")
else:
    print("The number does not satisfy the condition.")

