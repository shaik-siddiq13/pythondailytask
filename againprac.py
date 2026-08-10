# I. Strings – Built-in Practice (71–80)
# Convert a string to uppercase.

text = input("Enter a string:")
print(text.upper())

# Convert a string to lowercase.
text = input("Enter a string:")
print(text.lower())

# Remove extra spaces from a string.

text = input("Enter a string: ")

print(text.strip())

# Replace one word in a string with another.

text = input("Enter a string: ")

old_word = input("Enter word to replace: ")
new_word = input("Enter new word: ")

print(text.replace(old_word, new_word))

# Split a string into a list of words.

text = input("Enter a string: ")
words = text.split()
print(words)

# Join a list of words into a single string.
words = ["Python", "SQL", "AWS"]
result = " ".join(words)
print(result)

# Count how many times a letter appears in a string.
text = input("Enter a string: ")
letter = input("Enter a letter: ")
print(text.count(letter))

# Find the position of a character in a string.
text = input("Enter a string: ")
char = input("Enter a character: ")
print(text.find(char))

# Check if a string contains only letters and numbers.
text = input("Enter a string: ")

if text.isalnum():
    print("Contains only letters and numbers")
else:
    print("Contains other characters")

# Check if a string contains only digits.
text = input("Enter a string: ")

if text.isdigit():
    print("Contains only digits")
else:
    print("Contains non-digit characters")

# Lists – Built-in Practice (81–90)
# Add an element to the end of a list.
numbers = [10,20,30,40]
numbers.append(50)
print(numbers)

# Add multiple elements to a list at once.
numbers = [10,20,30]
numbers.extend([40,50,60])
print(numbers)

# Insert an element at a specific position in a list.

numbers = [10,20,40]
numbers.insert(2,30)
print(numbers)

# Remove a specific element from a list.
numbers = [10, 20, 30, 40]

numbers.remove(30)

print(numbers)

# Remove the last element from a list.
numbers = [10, 20, 30, 40]

numbers.pop()

print(numbers)

# Arrange the elements of a list in ascending order.
numbers = [40, 10, 30, 20]

numbers.sort()

print(numbers)

# Reverse the order of elements in a list.
numbers = [10, 20, 30, 40]

numbers.reverse()

print(numbers)

# Find the position of an element in a list.
numbers = [10, 20, 30, 40]

print(numbers.index(30))

# Count how many times a number appears in a list.
numbers = [10, 20, 10, 30, 10]

print(numbers.count(10))

# Remove all elements from a list.
numbers = [10, 20, 30]

numbers.clear()

print(numbers)

# Dictionaries – Built-in Practice (91–100)
# Print all keys of a dictionary
student = {
    "name": "Siddiq",
    "age": 23,
    "city": "Hyderabad"
}

print(student.keys())

# Print all values of a dictionary.
student = {
    "name": "Siddiq",
    "age": 23,
    "city": "Hyderabad"
}

print(student.values())

# Print all key-value pairs of a dictionary.
student = {
    "name": "Siddiq",
    "age": 23,
    "city": "Hyderabad"
}

print(student.items())

# Access the value of a key safely.
student = {
    "name": "Siddiq",
    "age": 23
}

print(student.get("age"))

# Add a new key-value pair to a dictionary. 
student = {
    "name": "Siddiq",
    "age": 23
}

student["city"] = "Hyderabad"

print(student)

# Remove a specific key from a dictionary.
student = {
    "name": "Siddiq",
    "age": 23,
    "city": "Hyderabad"
}

student.pop("age")

print(student)

# Remove the last inserted item from a dictionary.
student = {
    "name": "Siddiq",
    "age": 23,
    "city": "Hyderabad"
}

student.popitem()

print(student)

# Check if a key exists in a dictionary.
student = {
    "name": "Siddiq",
    "age": 23
}

if "age" in student:
    print("Key Exists")
else:
    print("Key Not Found")

# Create a dictionary with given keys and the same default value.
keys = ["name", "age", "city"]

student = dict.fromkeys(keys, "Not Available")

print(student)

# Make a copy of a dictionary.
student = {
    "name": "Siddiq",
    "age": 23
}

new_student = student.copy()

print(new_student)

#  . Python Coding Questions 
# 🔄 Lists
# Write a loop that prints only the even numbers from a list.
numbers = [10, 15, 20, 25, 30, 35, 40]

for num in numbers:
    if num % 2 == 0:
        print(num)

# Given a list of integers, use a loop and conditionals to separate positive and negative numbers into two new lists.
numbers = [10, -5, 20, -15, 30, -25, 0]

positive = []
negative = []

for num in numbers:
    if num >= 0:
        positive.append(num)
    else:
        negative.append(num)
print(positive)
print(negative)

# Write a loop that prints "Big" if a list element is greater than 50, otherwise print "Small".
numbers = [25,75,40,90,10]

for num in numbers:
    if num > 50:
        print(num, "- Big")
    else:
        print(num, "-small")

# Use a loop to count how many elements in a list are divisible by 3.
numbers = [3,7,9,12,15,20]

count = 0
for num in numbers:
    if num % 3 == 0:
        count += 1
print(count)

# Write a loop that replaces all negative numbers in a list with 0.
numbers = [10,-5,20,-15,30,-25]

for i in range(len(numbers)):
    if numbers[i] < 0:
        numbers[i] = 0
print(numbers)

#  Tuples
# Write a loop that prints elements of a tuple only if they are greater than 10.
numbers = (5,12,8,20,15,3)

for num in numbers:
    if num > 10:
        print(num)
    
# Given a tuple of numbers, use a loop to print "Odd" or "Even" for each element.
numbers = (11,20,35,42,55)
for num in numbers:
    if num % 2 == 0:
        print(num,"-Even")
    else:
        print(num,"-odd")

# Write a loop that finds the largest odd number in a tuple.
numbers = (10, 25, 18, 45, 32, 39)

largest = None

for num in numbers:
    if num % 2 != 0:
        if largest is None or num > largest:
            largest = num

print("Largest Odd Number:", largest)

# Use a loop to count how many elements in a tuple are prime numbers.
numbers = (2,4,5,6,7,9,11)

count = 0

for num in numbers:
    if num > 1:
        is_prime = True

        for i in range(2,num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            count += 1
print(count)

# Write a loop that prints "High" if a tuple element is above 100, otherwise "Low".
numbers = (50,120,90,150,30)

for num in numbers:
    if num > 100:
        print(num,"-High")
    else:
        print(num,"-Low")


# Sets
# Write a loop that prints only odd numbers from a set.
numbers = {2,5,8,11,14,17,20}

for i in numbers:
    if i % 2 == 0:
        print(i)
    
# Given a set of integers, use a loop to remove all numbers less than 5.
numbers = {2,4,5,7,1,9,3}

for i in numbers.copy():
    if i < 5:
        numbers.remove(i)
print(numbers)

# Write a loop that prints "Found" if the set contains the number 10, otherwise "Not Found".
numbers = {2,4,6,8,10}

found = False

for i in numbers:
    if i == 10:
        found = True
        break
if found:
    print("Found")
else:
    print("Not Found")

# Use a loop to build a new set containing only squares of even numbers from another set.
numbers = {1,2,3,4,5,6}

square_set = set()
for i in numbers:
    if i % 2 == 0:
        square_set.add(i * i)
print(square_set)

# Write a loop that prints "Duplicate" if an element already exists in a set while iterating through a list.
numbers = [1,2,3,2,4,5,1,6]

visited = set()

for i in numbers:
    if i in visited:
        print(i,"Duplicate")
    else:
        visited.add(i)

# 🔄 Strings
# Write a loop that counts vowels in a string using conditionals.
text = "Python Programming"
count = 0

for ch in text:
    if ch.lower() in "aeiou":
        count += 1

print("Vowels =",count)

# Use a loop to print "Digit" if a character is numeric, otherwise print "Letter".
text = "A1B2C3"

for ch in text:
    if ch.isdigit():
        print(ch,"Digit")
    else:
        print(ch,"Letter")
# Write a loop that prints only uppercase characters from a string.
text = "PyTHon ProGRAMMing"

for ch in text:
    if ch.isupper():
        print(ch)
# Given a string, use a loop to count how many times "a" appears.
text = "banana"

count = 0

for ch in text:
    if ch == "a":
        count += 1
print("count =",count)
# Write a loop that prints "Palindrome" if a string reads the same forward and backward, otherwise "Not Palindrome".
text = "madam"

reverse = ""
for ch in text:
    reverse = ch + reverse

if text == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")

#  Dictionaries
# Write a loop that prints dictionary keys only if their values are greater than 50.
students = {
    "Rahul": 45,
    "Anil": 80,
    "Priya": 60,
    "John": 35
}

for key in students:
    if students[key] > 50:
        print(key)
# Given a dictionary of student names and marks, use a loop to print "Pass" if marks ≥ 40, otherwise "Fail".
students = {
    "Rahul": 35,
    "Anil": 80,
    "Priya": 60,
    "John": 25
}
for key in students:
    if students[key] >= 40:
        print(key,"Pass")
    else:
        print(key,"Fail")
# Write a loop that counts how many dictionary values are even.
numbers = {
    "A": 10,
    "B": 15,
    "C": 20,
    "D": 25,
    "E": 30
}
count = 0

for key in numbers:
    if numbers[key] % 2 == 0:
        count += 1
print("Even values =",count)
# Use a loop to print "Starts with A" if a key begins with "A", otherwise print "Other".
students = {
    "Anil": 80,
    "Rahul": 60,
    "Arjun": 90,
    "John": 70
}
for key in students:
    if key.startswith("A"):
        print(key,"Starts with A")
    else:
        print(key,"other")
# Write a loop that finds the maximum value in a dictionary and prints the corresponding key.
students = {
    "Rahul": 45,
    "Anil": 80,
    "Priya": 60,
    "John": 90
}
max_key = ""
max_value = 0

for key in students:
    if students[key] > max_value:
        max_value = students[key]
        max_key = key

print(max_value)
print(max_key)

#  Mixed Loops + Conditionals
# Write a loop that prints numbers from 1 to 20, but skips multiples of 5.
for i in range(1,21):
    if i % 5 == 0:
        continue
    print(i)

# Use a loop to print numbers from 1 to 15, but stop when you reach 10.
for i in range(1,16):
    if i == 10:
        break
    print(i)
# Write a loop that prints "Prime" if a number is prime, otherwise "Not Prime", for numbers 2–20.
for num in range(2,21):
    prime = True

    for i in range(2,num):
        if num % i == 0:
            prime = False
            break
    if prime:
        print(num,"Prime")
    else:
        print(num,"Not Prime")
# Use a loop to print squares of numbers from 1 to 10, but only if the square is less than 50.
for i in range(1,11):
    square = i * i
    if square < 50:
        print(square)
# Write a loop that iterates through a list of tuples (name, age) and prints "Adult" if age ≥ 18, otherwise "Minor".
people = [
    ("Rahul", 20),
    ("Priya", 17),
    ("John", 25),
    ("Anu", 15)
]
for name,age in people:
    if age >= 18:
        print(name,"Adult")
    else:
        print(name,"Minor")

# Break & Continue Practice
# Write a loop that prints numbers from 1 to 10, but stops completely when the number is 6.
for i in range(1,11):
    if i == 6:
        break
    print(i)
# Write a loop that prints numbers from 1 to 10, but skips printing the number 5.
for i in range(1,11):
    if i == 5:
        continue
    print(i)
# Write a loop that prints only odd numbers between 1 and 10 using continue.
for i in range(1,11):
    if i % 2 == 0:
        continue
    print(i)
# Write a loop that prints numbers from 1 to 20, but breaks when the number is divisible by 7.
for i in range(1,21):
    if i % 7 == 0:
        break
    print(i)
# Write a loop that prints numbers from 1 to 10, but skips all even numbers.
for i in range(1,11):
    if i % 2 == 0:
        continue
    print(i)
# Write a loop that prints numbers from 1 to 10, but stops when the number is greater than 8.
for i in range(1,11):
    if i > 8:
        break
    print(i)
# Write a loop that prints numbers from 1 to 15, but skips numbers divisible by 3.
for i in range(1,16):
    if i % 3 == 0:
        continue
    print(i)
# Write a loop that prints numbers from 1 to 10, but breaks when the number is equal to 4.
for i in range(1,11):
    if i == 4:
        break
    print(i)
# Write a loop that prints numbers from 1 to 10, but skips printing 2 and 7.
for i in range(1,11):
    if i == 2 or i == 7:
        continue
    print(i)
# Write a loop that prints numbers from 1 to 10, but breaks when the number is 9.
for i in range(1,11):
    if i == 9:
        break
    print(i)

# 🔹 Ternary Operator Practice
# Write a program that checks if a number is even or odd using a ternary operator.
num = 10
print("Even") if num % 2 == 0 else print("Odd")
# Write a program that prints "Positive" if a number is greater than 0, otherwise "Negative or Zero".
num = -5
print("Positive") if num > 0 else print("Negative")
# Write a program that prints "Adult" if age ≥ 18, otherwise "Minor".
age = 20
print("Adult") if age >= 18 else print("Minor")
# Write a program that prints "Pass" if marks ≥ 40, otherwise "Fail".
marks = 35
print("pass") if marks >= 40 else print("Fail") 
# Write a program that prints "Big" if a number > 100, otherwise "Small".
num = 150

print("Big") if num > 100 else print("Small")
# Write a program that prints "Equal" if two numbers are the same, otherwise "Not Equal".
a = 10
b = 20
print("Equal") if a == b else print("Not Equal")
# Write a program that prints "Divisible by 5" if a number is divisible by 5, otherwise "Not Divisible".
num = 25
print("Divisible by 5") if num % 5 == 0 else print("Not Divisible")
# Write a program that prints "Leap Year" if a year is divisible by 4, otherwise "Not Leap Year".
year = 2024
print("Leap Year") if year % 4 == 0 else print("NOt Leap Year")
# Write a program that prints "Yes" if a number is positive, otherwise "No".
num = 10
print("yes") if num > 0 else print("NO")
# Write a program that prints "First" if a > b, otherwise "Second".
a = 25
b = 15
print("First") if a > b else print("Second")


# Section 1: Basic Function Creation (Positional Arguments)
# Write a function add_numbers(a, b) that returns the sum of two numbers. Call it with add_numbers(3, 5).
def add_numbers(a,b):
    return a + b
result = add_numbers(3,5)
print(result)
# Create a function multiply(x, y) that multiplies two numbers. Call it with positional arguments.
def multiply(x,y):
    return x * y
result = multiply(4,5)
print(result)
# Define a function greet(name) that prints "Hello, <name>!". Call it with "Alice".
def greet(name):
    print("Hello,",name + "!")
greet("Alice")
# Write a function power(base, exponent) that returns base ** exponent. Call it with power(2, 3).
def power(base,exponent):
    return base ** exponent
result = power(2,3)
print(result)
# Create a function area_rectangle(length, width) that returns the area. Call it with area_rectangle(10, 5).
def area_rectangle(legth,width):
    return legth * width
result = area_rectangle(10,5)
print(result)

#  Section 2: Keyword Arguments
# Modify greet(name) to accept a keyword argument. Call it as greet(name="Bob").
def greet(name):
    print("Hello,",name + "!")
greet(name="Bob")
# Write a function introduce(name, age) that prints "My name is <name> and I am <age> years old." Call it using keyword arguments.
def introduce(name,age):
    print("My name is",name, "and I am", age, "years old")
introduce("Siddiq",23)
# Create a function calculate_price(item, price) and call it with keyword arguments.
def calculate_price(item,price):
    print("Item:",item)
    print("Price:",price)
calculate_price("laptop",50000)
# Write a function student_info(name, grade) and call it as student_info(grade="A", name="John").
def student_info(name,grade):
    print("Name:",name)
    print("Grade:",grade)
student_info("John","A")
# Define book_details(title, author) and call it using keyword arguments.
def book_details(title,author):
    print("title:",title)
    print("Author:",author)
book_details("HArry Potter","JK")

#  Section 3: Default Arguments
# Write a function greet(name="Guest") that prints "Hello, <name>!". Call it without passing a name.
def greet(name = "Guest"):
    print("Hello,",name + "!")
greet()
# Create a function discount(price, percent=10) that applies a discount. Call it with and without the percent.
def discount(price,percent=10):
    final_price = price - (price * percent / 100)
    return final_price
print(discount(1000))
print(discount(1000,20))
# Define welcome_message(message="Welcome to Python!"). Call it without arguments.
def welcome_message(message = "Welcome to Python!"):
    print(message)
welcome_message()
# Write a function circle_area(radius, pi=3.14) that calculates area. Call it with only radius.
def circle_area(radius, pi = 3.14):
    area = pi * radius * radius
    return area
print(circle_area(5))
# Create print_date(day, month="March", year=2026) and call it with just day.
def print_date(day,month = "March", year = 2026):
    print(day,month,year)
print_date(15)

#  Section 4: Mixing Positional & Keyword Arguments
# Write order_food(item, quantity=1) and call it with order_food("Pizza").
def order_food(item,quantity = 1):
    print("Item:",item)
    print("Quantity:",quantity)
order_food("Pizza")
# Create travel(destination, days=7) and call it with travel("Paris", days=10).
def travel(destination,days = 7):
    print("Destination:",destination)
    print("Days:",days)
travel("Paris",days = 10)
# Define movie_ticket(movie, price=200, seat="Regular"). Call it with positional and keyword arguments.
def movie_ticket(movie,price=200, seat = "Regular"):
    print("movie:",movie)
    print("price:",price)
    print("seat:",seat)
movie_ticket("Varanasi",seat = "Premium")
# Write exam_score(student, subject="Math", score=100) and call it with mixed arguments.
def exam_score(student,subject="Math",score = 100):
    print("student:",student)
    print("subject:",subject)
    print("score:",score)
exam_score("Siddiq")
# Create car_rental(car, days=5, insurance=True) and call it with both positional and keyword arguments.
def car_rental(car,days = 5, insurance=True):
    print("Car:",car)
    print("Days:",days)
    print("Insurance:",insurance)
car_rental("BMW")

# 🔹 Section 5: Using *args
# Write a function sum_all(*args) that returns the sum of all numbers passed.
def sum_all(*args):
    total = 0
    for i in args:
        total += i
    return total 
print(sum_all(10,20,30,40))
# Create print_names(*args) that prints all names given.
def print_names(*args):
    for name in args:
        print(name)
print_names("Alice","BOb","sid","Rahul")
# Define multiply_all(*args) that multiplies all numbers.
def multiply_all(*args):
    result = 1
    for i in args:
        result *= i
    return result
print(multiply_all(2,3,4))
# Write max_number(*args) that returns the largest number.
def max_number(*args):
    maximum = args[0]

    for i in args:
        if i > maximum:
            maximum = i
    return maximum
print(max_number(12,45,8,90,23))
# Create average(*args) that calculates the average of numbers.
def average(*args):
    total = 0
    for i in args:
        total += i
    return total / len(args)
print(average(10,20,30,40))

# 🔹 Section 6: Using **kwargs
# Write a function print_info(**kwargs) that prints all key-value pairs.
def print_info(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)
print_info(name = "Siddiq",age = 23,city = "Hyderabad")
# Create student_profile(**kwargs) that prints student details.
def student_profile(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)
student_profile(name="Siddiq",grade="A",marks=95)
# Define car_details(**kwargs) that prints car attributes.
def car_details(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)
car_details(brand="BMW",model="XS",color="Black")
# Write employee_data(**kwargs) that prints employee info.
def employee_data(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)
employee_data(name="Siddiq",salary = 50000,department="IT")
# Create settings(**kwargs) that prints configuration settings.
def settings(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)
settings(theme="Dark",language="English",volume = 80)

# Section 7: Combining *args and **kwargs
# Write mixed_function(*args, **kwargs) that prints both.
def mixed_function(*args, **kwargs):
    print("Positional Arguments:")
    for i in args:
        print(i)

    print("Keyword Arguments:")
    for key, value in kwargs.items():
        print(key, ":", value)

mixed_function(10, 20, 30, name="Alice", city="Hyderabad")
# Create register_user(*args, **kwargs) that prints positional and keyword arguments.
def register_user(*args, **kwargs):
    print("User Data:")

    print("Positional:")
    for i in args:
        print(i)

    print("Keyword:")
    for key, value in kwargs.items():
        print(key, ":", value)

register_user("Rahul", 22, city="Hyderabad", email="rahul@gmail.com")
# Define shopping_cart(*args, **kwargs) that prints items and details.
def shopping_cart(*args, **kwargs):
    print("Items:")
    for item in args:
        print(item)

    print("Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

shopping_cart("Laptop", "Mouse", "Keyboard",
              total=60000,
              payment="Online")
# Write event_details(*args, **kwargs) that prints event info.
def event_details(*args, **kwargs):
    print("Event Information")

    print("Positional:")
    for i in args:
        print(i)

    print("Keyword:")
    for key, value in kwargs.items():
        print(key, ":", value)

event_details("Python Workshop",
              "Hyderabad",
              date="20 July",
              organizer="ABC Institute")
# Create log_data(*args, **kwargs) that prints logs.
def log_data(*args, **kwargs):
    print("Logs:")

    print("Messages:")
    for message in args:
        print(message)

    print("Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

log_data("Login Successful",
         "File Uploaded",
         user="John",
         status="Success")

# Section 8: Practice Challenges
# Write a function calculate_total(price, quantity=1, tax=5) that returns total cost.
def calculate_total(price, quantity=1, tax=5):
    total = price * quantity
    total = total + (total * tax / 100)
    return total

print(calculate_total(100))
print(calculate_total(100, 2))
print(calculate_total(100, 2, 10))
# Create greet_people(*args, greeting="Hello") that greets multiple people.
def greet_people(*args, greeting="Hello"):
    for name in args:
        print(greeting, name)

greet_people("Alice", "Bob", "John")
# Define student_report(name, *args, **kwargs) that prints name, subjects, and extra info.
def student_report(name, *args, **kwargs):

    print("Name:", name)

    print("Subjects:")
    for subject in args:
        print(subject)

    print("Extra Information:")
    for key, value in kwargs.items():
        print(key, ":", value)

student_report(
    "John",
    "Math",
    "Science",
    "English",
    age=20,
    grade="A"
)
# Write recipe(ingredient1, ingredient2, *args, **kwargs) that prints recipe details.
def recipe(ingredient1, ingredient2, *args, **kwargs):

    print("Main Ingredients:")
    print(ingredient1)
    print(ingredient2)

    print("Extra Ingredients:")
    for item in args:
        print(item)

    print("Recipe Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

recipe(
    "Rice",
    "Chicken",
    "Salt",
    "Pepper",
    "Oil",
    time="45 Minutes",
    servings=4
)
# Create bank_account(name, balance=0, **kwargs) that prints account info.
def bank_account(name, balance=0, **kwargs):

    print("Account Holder:", name)
    print("Balance:", balance)

    print("Other Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

bank_account(
    "Rahul",
    balance=5000,
    account_type="Savings",
    branch="Hyderabad"
)

# Section 9: Real-Life Scenarios
# Write flight_booking(destination, *args, **kwargs) that prints booking details.
def flight_booking(destination, *args, **kwargs):

    print("Destination:", destination)

    print("Passengers:")
    for passenger in args:
        print(passenger)

    print("Booking Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

flight_booking(
    "Dubai",
    "Rahul",
    "Anil",
    date="25 July",
    seat="Window",
    class_type="Business"
)
# Create hotel_reservation(name, nights=1, **kwargs) that prints reservation info.
def hotel_reservation(name, nights=1, **kwargs):

    print("Customer:", name)
    print("Nights:", nights)

    print("Reservation Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

hotel_reservation(
    "John",
    nights=3,
    room="Deluxe",
    city="Hyderabad"
)
# Define order_summary(item, quantity=1, *args, **kwargs) that prints order details.
def order_summary(item, quantity=1, *args, **kwargs):

    print("Item:", item)
    print("Quantity:", quantity)

    print("Extra Items:")
    for extra in args:
        print(extra)

    print("Order Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

order_summary(
    "Pizza",
    2,
    "Coke",
    "French Fries",
    payment="Online",
    address="Hyderabad"
)
# Write game_score(player, *args, **kwargs) that prints scores.
def game_score(player, *args, **kwargs):

    print("Player:", player)

    print("Scores:")
    for score in args:
        print(score)

    print("Game Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

game_score(
    "Rahul",
    50,
    75,
    100,
    level="Expert",
    game="Cricket"
)
# Create conference_registration(name, *args, **kwargs) that prints registration details.
def conference_registration(name, *args, **kwargs):

    print("Participant:", name)

    print("Sessions:")
    for session in args:
        print(session)

    print("Registration Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

conference_registration(
    "Alice",
    "Python",
    "Data Science",
    organization="ABC Ltd",
    city="Bangalore"
)

# Section 10: Advanced Practice
# Write calculator(operation, *args) that performs sum, multiply, etc.
def calculator(operation, *args):

    if operation == "sum":
        total = 0
        for i in args:
            total += i
        print("Sum =", total)

    elif operation == "multiply":
        result = 1
        for i in args:
            result *= i
        print("Multiplication =", result)

    else:
        print("Invalid Operation")

calculator("sum", 10, 20, 30)
calculator("multiply", 2, 3, 4)
# Create profile(name, age, *args, **kwargs) that prints full profile.
def profile(name, age, *args, **kwargs):

    print("Name:", name)
    print("Age:", age)

    print("Skills:")
    for skill in args:
        print(skill)

    print("Other Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

profile(
    "Rahul",
    22,
    "Python",
    "SQL",
    city="Hyderabad",
    experience="2 Years"
)
# Define task_manager(task, priority="Medium", *args, **kwargs) that prints task details.
def task_manager(task, priority="Medium", *args, **kwargs):

    print("Task:", task)
    print("Priority:", priority)

    print("Sub Tasks:")
    for subtask in args:
        print(subtask)

    print("Task Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

task_manager(
    "Develop Website",
    "High",
    "Frontend",
    "Backend",
    deadline="20 July",
    status="In Progress"
)
# Write music_playlist(*args, **kwargs) that prints songs and playlist info.
def music_playlist(*args, **kwargs):

    print("Songs:")
    for song in args:
        print(song)

    print("Playlist Information:")
    for key, value in kwargs.items():
        print(key, ":", value)

music_playlist(
    "Shape of You",
    "Believer",
    "Perfect",
    playlist="My Favorites",
    mode="Shuffle"
)
# Create smart_home(device, *args, **kwargs) that prints device settings.
def smart_home(device, *args, **kwargs):

    print("Device:", device)

    print("Commands:")
    for command in args:
        print(command)

    print("Settings:")
    for key, value in kwargs.items():
        print(key, ":", value)

smart_home(
    "Smart Light",
    "Turn On",
    "Increase Brightness",
    brightness=80,
    color="White"
)

#   Functions Coding Questions
# 🔹 List-based Questions
# Write a function that takes a list of numbers and returns the sum.
def list_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
numbers = [10,20,30,40]
print(list_sum(numbers))
# Pass a list of strings to a function and return the longest string.
def longest_string(words):
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest
words = ["Apple","Banana","Watermelon","Kiwi"]
print(longest_string(words))
# Create a function that accepts a list and returns a new list with duplicates removed.
def remove_duplicates(items):
    new_list = []
    for item in items:
        if item not in new_list:
            new_list.append(item)
    return new_list
numbers = [1,2,2,3,4,4,5]
print(remove_duplicates(numbers))
# Write a function that takes a list of integers and returns only the even numbers.
def even_numbers(numbers):
    even = []
    for num in numbers:
        if num % 2 == 0:
            even.append(num)
    return even 
numbers = [10,15,20,25,30]
print(even_numbers(numbers))
# Pass a list of numbers and return the maximum and minimum values.
def max_min(numbers):

    maximum = numbers[0]
    minimum = numbers[0]

    for num in numbers:

        if num > maximum:
            maximum = num

        if num < minimum:
            minimum = num

    return maximum, minimum

numbers = [45, 10, 90, 35, 5]

print(max_min(numbers))

# Write a function that takes a list and returns it reversed.
def reverse_list(items):
    new_list = []

    for i in range(len(items)-1,-1,-1):
        new_list.append(items[i])
    return new_list
numbers = [10,20,30,40]

print(reverse_list(numbers))
# Create a function that accepts a list of words and returns them sorted alphabetically.
def sort_words(words):
    words.sort()
    return words
words = ["Banana","Apple","Orange","Mango"]
print(sort_words(words))
# Write a function that takes a list of integers and returns their average.
def average(numbers):
    total = 0
    for num in numbers:
        total += num 
    return total / len(numbers)
numbers = [10,20,30,40]
print(average(numbers))
# Pass a list of strings and return a list of their lengths.
def string_lengths(words):
    lengths = []
    for word in words:
        lengths.append(len(word))
    return lengths
words = ["Python","SQL","Java"]
print(string_lengths(words))
# Write a function that takes a list of numbers and returns the product of all elements.
def product(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result 
numbers = [2,3,4]
print(product(numbers))


#  Tuple-based Questions
# Write a function that takes a tuple of numbers and returns the sum.
def tuple_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
numbers = (10,20,30,40)
print(tuple_sum(numbers))

# Pass a tuple of strings and return the shortest string.
def shortest_string(words):
    shortest = words[0]
    for word in words:
        if len(word) < len(shortest):
            shortest = word
    return shortest
words = ("Apple","Banana","Cat","Watermelon")
print(shortest_string(words))
# Create a function that accepts a tuple and returns it as a list.
def tuple_to_list(data):
    new_list = []
    for item in data:
        new_list.append(item)
    return new_list
numbers = (10,20,30,40)
print(tuple_to_list(numbers))
# Write a function that takes a tuple of integers and returns the count of odd numbers.
def count_odd(numbers):

    count = 0

    for num in numbers:
        if num % 2 != 0:
            count += 1

    return count

numbers = (10, 15, 21, 30, 45)

print(count_odd(numbers))
# Pass a tuple of numbers and return the second largest value.
def second_largest(numbers):

    first = second = float("-inf")

    for num in numbers:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num

    return second

numbers = (10, 45, 80, 60, 30)

print(second_largest(numbers))
# Write a function that takes a tuple and returns it reversed.
def reverse_tuple(data):

    new_tuple = ()

    for i in range(len(data)-1, -1, -1):
        new_tuple += (data[i],)

    return new_tuple

numbers = (10, 20, 30, 40)

print(reverse_tuple(numbers))
# Create a function that accepts a tuple of words and returns them joined into a single string.
def join_words(words):

    result = ""

    for word in words:
        result += word + " "

    return result.strip()

words = ("Python", "is", "easy")

print(join_words(words))
# Write a function that takes a tuple of integers and returns a tuple with each element squared.
def square_tuple(numbers):
    result = ()
    for num in numbers:
        result += (num ** 2,)
    return result
numbers = (2,3,4,5)
print(square_tuple(numbers))
# Pass a tuple of strings and return the one with the maximum vowels.
def max_vowels(words):

    vowels = "aeiouAEIOU"
    max_word = words[0]
    max_count = 0

    for word in words:
        count = 0

        for ch in word:
            if ch in vowels:
                count += 1

        if count > max_count:
            max_count = count
            max_word = word

    return max_word

words = ("Sky", "Education", "Apple", "Book")

print(max_vowels(words))
# Write a function that takes a tuple and returns the number of unique elements.	
def unique_count(data):
    unique = set(data)
    return len(unique)
numbers = (1,2,2,3,4,4,5)
print(unique_count(numbers))

#  String-based Questions
# Write a function that takes a string and returns it reversed.
def reverse_string(text):

    reversed_text = ""

    for i in range(len(text)-1, -1, -1):
        reversed_text += text[i]

    return reversed_text

print(reverse_string("Python"))
# Pass a string and return the count of vowels.
def count_vowels(text):

    vowels = "aeiouAEIOU"
    count = 0

    for ch in text:
        if ch in vowels:
            count += 1

    return count

print(count_vowels("Python Programming"))
# Create a function that accepts a string and returns whether it is a palindrome.
def palindrome(text):

    reverse = ""

    for i in range(len(text)-1, -1, -1):
        reverse += text[i]

    if text == reverse:
        return "Palindrome"
    else:
        return "Not Palindrome"

print(palindrome("madam"))
print(palindrome("python"))
# Write a function that takes a string and returns the frequency of each character.
def character_frequency(text):

    frequency = {}

    for ch in text:
        if ch in frequency:
            frequency[ch] += 1
        else:
            frequency[ch] = 1

    return frequency

print(character_frequency("banana"))
# Pass a string and return the first non-repeated character.
def first_non_repeated(text):

    for ch in text:
        if text.count(ch) == 1:
            return ch

    return None

print(first_non_repeated("aabbcdde"))
# Write a function that takes a string and returns it in uppercase.
def to_upper(text):

    return text.upper()

print(to_upper("python"))
# Create a function that accepts a string and returns the number of words.
def word_count(text):

    words = text.split()

    return len(words)

print(word_count("Python is easy to learn"))
# Write a function that takes a string and returns all unique characters.
def unique_characters(text):

    unique = ""

    for ch in text:
        if ch not in unique:
            unique += ch

    return unique

print(unique_characters("programming"))
# Pass a string and return the most frequent character.
def most_frequent(text):

    max_char = ""
    max_count = 0

    for ch in text:
        count = text.count(ch)

        if count > max_count:
            max_count = count
            max_char = ch

    return max_char

print(most_frequent("banana"))
# Write a function that takes a string and returns it without spaces.
def remove_spaces(text):

    result = ""

    for ch in text:
        if ch != " ":
            result += ch

    return result

print(remove_spaces("Python is easy"))

#  Dictionary-based Questions
# Write a function that takes a dictionary and returns the sum of all values.
def sum_values(data):

    total = 0

    for value in data.values():
        total += value

    return total

student = {
    "Math": 90,
    "Science": 85,
    "English": 95
}

print(sum_values(student))
# Pass a dictionary and return the key with the maximum value.
def max_value_key(data):

    max_key = list(data.keys())[0]
    max_value = data[max_key]

    for key, value in data.items():
        if value > max_value:
            max_value = value
            max_key = key

    return max_key

student = {
    "Math": 90,
    "Science": 85,
    "English": 95
}

print(max_value_key(student))
# Create a function that accepts a dictionary and returns a list of all keys.
def get_keys(data):

    keys = []

    for key in data:
        keys.append(key)

    return keys

student = {
    "Name": "Rahul",
    "Age": 22,
    "City": "Hyderabad"
}

print(get_keys(student))
# Write a function that takes a dictionary and returns a list of all values.
def get_values(data):

    values = []

    for value in data.values():
        values.append(value)

    return values

student = {
    "Name": "Rahul",
    "Age": 22,
    "City": "Hyderabad"
}

print(get_values(student))
# Pass a dictionary and return a new dictionary with keys and values swapped.
def swap_dictionary(data):

    new_dict = {}

    for key, value in data.items():
        new_dict[value] = key

    return new_dict

student = {
    "A": 1,
    "B": 2,
    "C": 3
}

print(swap_dictionary(student))
# Write a function that takes a dictionary and returns the number of items.
def count_items(data):

    count = 0

    for key in data:
        count += 1

    return count

student = {
    "Name": "Rahul",
    "Age": 22,
    "City": "Hyderabad"
}

print(count_items(student))
# Create a function that accepts a dictionary and returns whether a given key exists.
def key_exists(data, key):

    if key in data:
        return True
    else:
        return False

student = {
    "Name": "Rahul",
    "Age": 22
}

print(key_exists(student, "Age"))
print(key_exists(student, "City"))
# Write a function that takes a dictionary and returns the average of numeric values.
def average_values(data):

    total = 0

    for value in data.values():
        total += value

    return total / len(data)

marks = {
    "Math": 90,
    "Science": 80,
    "English": 100
}

print(average_values(marks))
# Pass a dictionary and return the key with the longest string value.
def longest_value_key(data):

    longest_key = ""

    longest_length = 0

    for key, value in data.items():

        if len(value) > longest_length:
            longest_length = len(value)
            longest_key = key

    return longest_key

student = {
    "Name": "Rahul",
    "City": "Hyderabad",
    "Country": "India"
}

print(longest_value_key(student))
# Write a function that takes a dictionary and returns a sorted list of keys.
def sorted_keys(data):

    keys = list(data.keys())

    keys.sort()

    return keys

student = {
    "City": "Hyderabad",
    "Age": 22,
    "Name": "Rahul"
}

print(sorted_keys(student))


#  Mixed Data Structure Questions
# Write a function that takes a list of tuples and returns the tuple with the largest sum.
def largest_sum_tuple(data):

    max_tuple = data[0]
    max_sum = sum(data[0])

    for t in data:
        if sum(t) > max_sum:
            max_sum = sum(t)
            max_tuple = t

    return max_tuple

data = [(1, 2), (5, 6), (3, 4)]

print(largest_sum_tuple(data))
# Pass a dictionary of lists and return the length of the longest list.
def longest_list_length(data):

    maximum = 0

    for value in data.values():
        if len(value) > maximum:
            maximum = len(value)

    return maximum

data = {
    "A": [1, 2],
    "B": [3, 4, 5],
    "C": [6]
}

print(longest_list_length(data))
# Create a function that accepts a list of strings and returns a dictionary with word lengths.
def word_lengths(words):

    result = {}

    for word in words:
        result[word] = len(word)

    return result

words = ["Python", "SQL", "Java"]

print(word_lengths(words))
# Write a function that takes a tuple of strings and returns a dictionary with frequency of each word.
def word_frequency(words):

    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency

words = ("apple", "banana", "apple", "orange", "banana")

print(word_frequency(words))
# Pass a list of dictionaries and return the dictionary with the maximum value for a given key.
def max_dictionary(data, key_name):

    maximum = data[0]

    for item in data:
        if item[key_name] > maximum[key_name]:
            maximum = item

    return maximum

students = [
    {"name": "John", "marks": 80},
    {"name": "Alice", "marks": 95},
    {"name": "Bob", "marks": 88}
]

print(max_dictionary(students, "marks"))
# Write a function that takes a string and returns a dictionary with counts of each word.
def count_words(sentence):

    words = sentence.split()

    result = {}

    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1

    return result

text = "python is easy python is powerful"

print(count_words(text))
# Create a function that accepts a list of numbers and returns a tuple of (sum, average, max, min).
def statistics(numbers):

    total = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)

    return (total, average, maximum, minimum)

numbers = [10, 20, 30, 40]

print(statistics(numbers))
# Write a function that takes a tuple of strings and returns a list of strings sorted by length.
def sort_by_length(words):

    result = list(words)

    result.sort(key=len)

    return result

words = ("Python", "SQL", "Java", "C")

print(sort_by_length(words))
# Pass a dictionary of tuples and return the tuple with the maximum length.
def longest_tuple(data):

    longest = ()

    for value in data.values():
        if len(value) > len(longest):
            longest = value

    return longest

data = {
    "A": (1, 2),
    "B": (3, 4, 5),
    "C": (6,)
}

print(longest_tuple(data))
# Write a function that takes a list of strings and returns a dictionary grouping them by their first letter.
def group_by_first_letter(words):

    result = {}

    for word in words:

        first = word[0]

        if first not in result:
            result[first] = []

        result[first].append(word)

    return result

words = ["apple", "ant", "banana", "ball", "cat"]

print(group_by_first_letter(words))


#  Integer Function Questions (51–60)
# 51. Write a function that takes an integer and returns whether it is prime.
def is_prime(num):

    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True

print(is_prime(17))
print(is_prime(20))
# 52. Pass an integer to a function and return its factorial.
def factorial(num):

    fact = 1

    for i in range(1, num + 1):
        fact *= i

    return fact

print(factorial(5))
# 53. Create a function that accepts an integer and returns the sum of its digits.
def sum_of_digits(num):

    total = 0

    while num > 0:
        digit = num % 10
        total += digit
        num = num // 10

    return total

print(sum_of_digits(1234))
# 54. Write a function that takes an integer and returns whether it is an Armstrong number.
def armstrong(num):

    original = num
    total = 0

    while num > 0:
        digit = num % 10
        total += digit ** 3
        num = num // 10

    return total == original

print(armstrong(153))
print(armstrong(123))
# 55. Pass an integer and return the reverse of its digits.
def reverse_number(num):

    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    return reverse

print(reverse_number(12345))
# 56. Write a function that takes an integer and returns whether it is a palindrome number.
def palindrome_number(num):

    original = num
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    return original == reverse

print(palindrome_number(121))
print(palindrome_number(123))
# 57. Create a function that accepts an integer and returns the count of even digits in it.
def count_even_digits(num):

    count = 0

    while num > 0:
        digit = num % 10

        if digit % 2 == 0:
            count += 1

        num = num // 10

    return count

print(count_even_digits(123456))
# 58. Write a function that takes an integer and returns the next Fibonacci number after it.
def next_fibonacci(num):

    a = 0
    b = 1

    while b <= num:
        c = a + b
        a = b
        b = c

    return b

print(next_fibonacci(10))
# 59. Pass an integer and return the greatest common divisor (GCD) of that integer and another fixed number.
def gcd(num):

    fixed = 24

    while fixed != 0:
        num, fixed = fixed, num % fixed

    return num

print(gcd(36))
# 60. Write a function that takes an integer and returns a list of all its divisors.
def divisors(num):

    result = []

    for i in range(1, num + 1):
        if num % i == 0:
            result.append(i)

    return result

print(divisors(12))

#  Map (10 Coding Questions)
# Use map() to square each number in [2, 4, 6, 8].
numbers = [2,4,6,8]
result = list(map(lambda x: x ** 2,numbers))
print(result)
# Convert an array of strings ["apple", "banana", "cherry"] into uppercase using map().
fruits = ["apple","banana","cherry"]
result = list(map(lambda x:x.upper(),fruits))
print(result)
# Extract the id property from an array of objects: [{id:1,name:"A"}, {id:2,name:"B"}, {id:3,name:"C"}]
students = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"},
    {"id": 3, "name": "C"}
]

result = list(map(lambda x: x["id"], students))

print(result)
# Add 5 to each element in [10, 20, 30] using map().
numbers = [10,20,30]
result = list(map(lambda x:x + 5,numbers))
print(result)
# Convert an array of numbers [1,2,3,4] into strings using map().
numbers = [1,2,3,4]
result = list(map(str,numbers))
print(result)
# Use map() to append "!" to each word in ["hi","hello","hey"].
words = ["hi", "hello", "hey"]

result = list(map(lambda x: x + "!", words))

print(result)
# Create a new array of lengths from ["dog","elephant","cat"].
animals = ["dog","elephant","cat"]
result = list(map(len,animals))
print(result)
# Use map() to transform [true,false,true] into ["YES","NO","YES"].
values = [True,False,True]
result = list(map(lambda x: "YES" if x else "NO",values))
print(result)
# Given [1,2,3], use map() to return [1,4,9].
numbers = [1, 2, 3]

result = list(map(lambda x: x * x, numbers))

print(result)
# Use map() to add a fullName property to each object in:[{first:"John",last:"Doe"}, {first:"Jane",last:"Smith"}]
people = [
    {"first": "John", "last": "Doe"},
    {"first": "Jane", "last": "Smith"}
]

result = list(map(
    lambda x: {
        "first": x["first"],
        "last": x["last"],
        "full_name": x["first"] + " " + x["last"]
    },
    people
))

print(result)


#  Filter (10 Coding Questions)
# Use filter() to get even numbers from [1,2,3,4,5,6].
numbers = [1,2,3,4,5,6]
result = list(filter(lambda x: x % 2 == 0, numbers))
print(result)
# Filter out words shorter than 4 letters from ["hi","hello","hey","world"].
words = ["hi", "hello", "hey", "world"]

result = list(filter(lambda x: len(x) >= 4, words))

print(result)
# From [10,25,30,45], filter numbers greater than 20.
numbers = [10,25,30,45]
result = list(filter(lambda x: x > 20,numbers))
print(result)
# Use filter() to get only truthy values from [0,1,false,2,"",3].
values = [0, 1, False, 2, "", 3]

result = list(filter(bool, values))

print(result)

# Filter out negative numbers from [5,-3,9,-1,0].
numbers = [5,-3,9,-1,0]
result = list(filter(lambda x: x >= 0, numbers))
print(result)
# Use filter() to get names starting with "A" from ["Alice","Bob","Andrew","Charlie"].
names = ["Alice", "Bob", "Andrew", "Charlie"]

result = list(filter(lambda x: x.startswith("A"), names))

print(result)

# From [100,200,300,400], filter numbers divisible by 200.
numbers = [100,200,300,400]
result = list(filter(lambda x: x % 200 == 0, numbers))
print(result)
# Use filter() to get objects with age > 18 from:[{name:"Tom",age:15},{name:"Jerry",age:20}]
people = [
    {"name": "Tom", "age": 15},
    {"name": "Jerry", "age": 20}
]

result = list(filter(lambda x: x["age"] > 18, people))

print(result)

# Filter out duplicate values from [1,2,2,3,4,4,5] using filter().
numbers = [1, 2, 2, 3, 4, 4, 5]

seen = set()

result = list(filter(
    lambda x: x not in seen and not seen.add(x),
    numbers
))

print(result)

# From ["red","blue","green","yellow"], filter colors containing "e".
colors = ["red","blue","green","yellow"]
result = list(filter(lambda x : "e" in x,colors))
print(result)

# Reduce (10 Coding Questions)
# Use reduce() to sum [1,2,3,4,5].
from functools import reduce
numbers = [1,2,3,4,5]
result = reduce(lambda x,y: x + y,numbers)
print(result)

# Find the maximum number in [10,25,30,5] using reduce().
from functools import reduce
numbers = [10,25,30,5]
result = reduce(lambda x,y: x if x > y else y, numbers )
print(result)
# Use reduce() to concatenate ["a","b","c"] into "abc".
from functools import reduce
letters = ["a","b","c"]
result = reduce(lambda x, y : x + y, letters)
print(result)
# Count occurrences of each element in [1,2,2,3,3,3] using reduce().
from functools import reduce
numbers = [1, 2, 2, 3, 3, 3]

result = reduce(
    lambda acc, x: acc | {x: acc.get(x, 0) + 1},
    numbers,
    {}
)

print(result)
# Use reduce() to flatten [[1,2],[3,4],[5]] into [1,2,3,4,5].
from functools import reduce
numbers = [[1, 2], [3, 4], [5]]

result = reduce(lambda x, y: x + y, numbers)

print(result)
# Calculate the product of [2,3,4] using reduce().
from functools import reduce
numbers = [2,3,4]
result = reduce(lambda x, y: x * y,numbers)
print(result)
# Use reduce() to find the longest word in ["cat","elephant","dog"].
from functools import reduce
words = ["cat", "elephant", "dog"]

result = reduce(
    lambda x, y: x if len(x) > len(y) else y,
    words
)

print(result)
# Build an object mapping names to ages from:[{name:"Tom",age:15},{name:"Jerry",age:20}]
from functools import reduce
people = [
    {"name": "Tom", "age": 15},
    {"name": "Jerry", "age": 20}
]

result = reduce(
    lambda acc, person: acc | {person["name"]: person["age"]},
    people,
    {}
)

print(result)
# Use reduce() to reverse ["a","b","c"] into "cba".
from functools import reduce
letters = ["a","b","c"]
result = reduce(lambda x, y : y + x,letters)
print(result)
# Calculate the average of [10,20,30,40] using reduce().
from functools import reduce
numbers = [10, 20, 30, 40]

total = reduce(lambda x, y: x + y, numbers)

average = total / len(numbers)

print(average)


# Generators 
# Write a generator that yields numbers from 1 to 20, but only if they are even.
def even_numbers():
    for i in range(1,21):
        if i % 2 == 0:
            yield i
for num in even_numbers():
    print(num)
# Create a generator that yields squares of numbers from 1 to 10 using a for loop.
def squares():
    for i in range(1,11):
        yield i ** 2
for num in squares():
    print(num)
# Implement a generator that yields numbers divisible by 3 up to 30.
def divisible_by_three():
    for i in range(1,21):
        if i % 3 == 0:
            yield i
for num in divisible_by_three():
    print(num)
# Write a generator that yields characters of a string, but skip vowels.
def skip_vowels(text):

    vowels = "aeiouAEIOU"

    for ch in text:
        if ch not in vowels:
            yield ch

for ch in skip_vowels("Python Programming"):
    print(ch)
# Create a generator that yields Fibonacci numbers up to n using a while loop.
def fibonacci(n):

    a = 0
    b = 1

    while a <= n:
        yield a
        a, b = b, a + b

for num in fibonacci(50):
    print(num)
# Implement a generator that yields prime numbers less than 50 (use conditionals).
def prime_numbers():

    for num in range(2, 50):

        prime = True

        for i in range(2, num):
            if num % i == 0:
                prime = False
                break

        if prime:
            yield num

for num in prime_numbers():
    print(num)
# Write a generator that yields numbers from 1 to 10, but stops if the number is greater than 7.
def stop_at_seven():

    for i in range(1, 11):
        if i > 7:
            break
        yield i

for num in stop_at_seven():
    print(num)
# Create a generator that yields odd numbers up to 15 using if conditions.
def odd_numbers():

    for i in range(1, 16):
        if i % 2 != 0:
            yield i

for num in odd_numbers():
    print(num)
# Implement a generator that yields factorials of numbers from 1 to 5.
def factorials():

    fact = 1

    for i in range(1, 6):
        fact *= i
        yield fact

for num in factorials():
    print(num)
# Write a generator that yields multiples of 5 up to 50.
def multiples_of_five():

    for i in range(5, 51, 5):
        yield i

for num in multiples_of_five():
    print(num)
# Create a generator that yields numbers from 1 to n, but only if they are not divisible by 2.
def odd_numbers(n):
    for i in range(1,n+1):
        if i % 2 != 0:
            yield i 
for num in odd_numbers(20):
    print(num)
# Implement a generator that yields the running sum of numbers in a list.
def running_sum(numbers):

    total = 0

    for num in numbers:
        total += num
        yield total

nums = [10, 20, 30, 40]

for total in running_sum(nums):
    print(total)
# Write a generator that yields binary representations of numbers from 1 to 10.
def binary_number():
    for i in range(1,11):
        yield bin(i)
for num in binary_number():
    print(num)
# Create a generator that yields elements of a list, but skips duplicates.
def unique_items(items):

    seen = set()

    for item in items:
        if item not in seen:
            seen.add(item)
            yield item

numbers = [1, 2, 2, 3, 4, 4, 5]

for num in unique_items(numbers):
    print(num)
# Implement a generator that yields rows of Pascal’s Triangle up to n.
def pascal_triangle(n):

    row = [1]

    for _ in range(n):
        yield row
        row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]

for row in pascal_triangle(5):
    print(row)

# Decorators
# Write a decorator that prints "Function is starting" before running a function.
def start_decorator(func):
    def wrapper():
        print("Function is starting")
        func()
    return wrapper
@start_decorator
def greet():
    print("Hello")
greet()
# Create a decorator that prints "Function has ended" after running a function.
def end_decorator(func):
    def wrapper():
        func()
        print("Function has ended")
    return wrapper
@end_decorator
def greet():
    print("Hello")
greet()
# Implement a decorator that prints the arguments passed to a function using a loop.
def show_arguments(func):

    def wrapper(*args):

        print("Arguments:")

        for arg in args:
            print(arg)

        func(*args)

    return wrapper


@show_arguments
def add(a, b):
    print(a + b)

add(10, 20)
# Write a decorator that checks if the input number is positive before running a function.
def positive_only(func):

    def wrapper(num):

        if num > 0:
            func(num)
        else:
            print("Number is not positive")

    return wrapper


@positive_only
def square(num):
    print(num * num)

square(5)
square(-2)
# Create a decorator that runs a function twice using a for loop.
def run_twice(func):

    def wrapper():

        for i in range(2):
            func()

    return wrapper


@run_twice
def greet():
    print("Hello")

greet()
# Implement a decorator that converts the output of a function to uppercase.
def uppercase(func):
    def wrapper():
        return func().upper()
    return wrapper
@uppercase
def message():
    return "welcome"
print(message())
# Write a decorator that prints "Start" before and "End" after a function runs.
def start_end(func):
    def wrapper():
        print("Start")
        func()
        print("End")
    return wrapper
@start_end
def work():
    print("working...")
work()
# Create a decorator that counts how many times a function has been called.
def count_calls(func):

    count = 0

    def wrapper():

        nonlocal count

        count += 1

        print("Called", count, "times")

        func()

    return wrapper


@count_calls
def hello():
    print("Hello")

hello()
hello()
hello()
# Implement a decorator that multiplies the return value of a function by 2.
def multiply_by_two(func):

    def wrapper():
        return func() * 2

    return wrapper


@multiply_by_two
def number():
    return 25

print(number())
# Write a decorator that only allows a function to run once.
def run_once(func):

    executed = False

    def wrapper():

        nonlocal executed

        if not executed:
            executed = True
            func()
        else:
            print("Function already executed")

    return wrapper


@run_once
def display():
    print("Welcome")

display()
display()
# Create a decorator that prints the name of the function being executed.
def function_name(func):

    def wrapper():
        print("Function Name:", func.__name__)
        func()

    return wrapper


@function_name
def greet():
    print("Hello")

greet()
# Implement a decorator that checks if the user is "admin" before running a function.
def admin_only(func):

    def wrapper(user):

        if user == "admin":
            func(user)
        else:
            print("Access Denied")

    return wrapper


@admin_only
def dashboard(user):
    print("Welcome Admin")

dashboard("admin")
dashboard("guest")
# Write a decorator that retries a function up to 3 times if it fails.
def retry(func):

    def wrapper():

        for i in range(3):

            try:
                func()
                break

            except Exception:
                print("Retry", i + 1)

    return wrapper


@retry
def test():
    print("Running")

test()
# Create a decorator that prints all items in a list returned by a function using a loop.
def print_list(func):

    def wrapper():

        result = func()

        for item in result:
            print(item)

    return wrapper


@print_list
def numbers():
    return [10, 20, 30, 40]

numbers()
# Implement a decorator that ensures a function always returns a dictionary.
def return_dictionary(func):
    def wrapper():
        result = func()
        if isinstance(result,dict):
            return result
        return {"result":result}
    return wrapper
@return_dictionary
def data():
    return "Python"

print(data())

