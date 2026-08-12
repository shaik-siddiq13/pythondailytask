# Conditional Statemnts
# 1. Check Even or Odd
num = int(input("Enter a number:"))

if num % 2 == 0:
    print("Even")
else:
    print("odd")

# 2. Check Positive, Negative, or Zero 
num = int(input("Enter a number:"))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# 3. Check Voting Eligibility 
age = int(input("Enter your age:"))

if age >= 18:
    print("Eligibility to vote")
else:
    print("Not eligible")

# 4. Find the Greatest of Two Numbers 
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))

if a > b:
    print("a is greater")
elif b > a:
    print("b is greater")
else:
    print("Both are equal")

# 5. Find the Largest of Three Numbers
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
c = int(input("Enter third number:"))

if a > b and a > c:
    print("a is largest")
elif b > a and b > c:
    print("b is largest")
else:
    print("C is largest")

# 6. Check Vowel or Consonant
ch = input("Enter a character:")

if ch in "aeiouAEIOU":
    print("vowel")
else:
    print("consonant")

# 7. Student Grade Calculator 

marks = int(input("Enter your marks:"))

if marks >= 95:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 75:
    print("Grade C")
else:
    print("Fail")

#8. Check Leap Year
year = int(input("Enter Year:"))

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap Year")

# 9. Simple Calculator 
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
operator = input("Enter Operator (+,-,*,/):")

if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    print(a / b)
else:
    print("Invalid Operator")

# 10. Login Validation 
username = input("Enter your username:")
password = input("Enter your password:")

if username == "admin" and password == "1234":
    print("Login Successfull")
else:
    print("LOgin Failed")

# LOOP
# Print numbers from 1 to 10
for i in range(1,11):
    print(i)

# 2: Print numbers from 10 to 1
for i in range(10,0,-1): # Range(start,stop,step)
    print(i)

# Program 3: Print even numbers from 1 to 20
for i in range(1,21):
    if i % 2 == 0:
        print(i)

# Program 4: Print odd numbers from 1 to 20
for i in range(1,21):
    if i % 2 != 0:
        print(i)

# Program 5: Find the sum from 1 to 10 
total = 0
for i in range(1,11):
    total = total + i
print(total)

# Program 6: Find the sum of even numbers from 1 to 20 
total = 0
for i in range(1,21):
    if i % 2 == 0:
        total += i
print(total)

# Program 7: Multiplication table

num = int(input("Enter a  number:"))

for i in range(1,11):
    result = num * i 
    print(num,"*",i,"=",result)

num = int(input("Enter a number:"))

for i in range(1,21):
    result = num * i 
    print(num,"*",i,"=",result)

# Program 8: Print every character 
name = "Siddiq"

for ch in name:
    print(ch)

# Program 9: Count vowels in a string
name = "python programming"
count = 0
for ch in name:
    if ch in "aeiou":
        count += 1
print("No.of vowels",count)

text = "python programming"

count = 0 

for ch in text:
    if ch in "aeiou":
        count += 1
print("No.of Vowels:",count)

# Program 10: Count digits

num = 12345
count = 0 

while num > 0:
    num = num // 10 
    count += 1
print("No.of digits:",count)

# Program 11: Sum of digits 

num = 12345

total = 0 

while num > 0:
    digit = num % 10 
    total += digit 
    num = num // 10 
print("Sum of digits:",total)

# Program 12: Reverse a Number 

num = 12345 

reverse = 0 

while num > 0:
    digit = num % 10 
    reverse = reverse * 10 + digit 
    num = num // 10 
print("Reversed NUmber:",reverse)

# Program 13: Factorial of a number 
num = 5
fact = 1 

for i in range(1,num+1):
    fact *= i
print("Factorial number:",fact)

# Program 14: Check whether a number is prime

num = 7 
count = 0 

for i in range(1,num + 1):
    if num % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not a Prime Number")

# PART 9 — break
# Program 15: Stop when number reaches 5

for i in range(1,6):
    if i == 5:
        break 
    print(i)

#PART 10 — continue
# Program 16: Skip even numbers
for i in range(1,11):
    if i % 2 == 0:
        continue 
    print(i)

# Program 17: Print pairs - Nested Loops 
for i in range(1,4):
    for j in range(1,4):
        print(i,j)

# PART 12 — PATTERN PROGRAMS
for i in range(1,6):
    for j in range(i):
        print("*",end="")
    print()

for i in range(1,6):
    for j in range(i):
        print("*",end="")
    print()

# PART 13 — FIBONACCI 
a = 0 
b =  1

for i in range(10):
    print(a)
    a,b = b, a + b 

# PART 14 — PALINDROME NUMBER 
num = 121 
original = num 
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10 
if original == reverse:
    print("Palindrome")
else:
    print("Not a Palindrome")

# 1. Print numbers from 1 to 50
for i in range(1,51):
    print(i)

# 2. Print even numbers from 1 to 50
for i in range(1,51):
    if i % 2 == 0:
        print(i)
# 3. Find the sum from 1 to 50
total = 0 
for i in range(1,50):
    total += i
print(total)

# 4. Find the factorial of 5
num = 5 
fact = 1
for i in range(1,num + 1):
    fact *= i
print(fact)
# 5. Print the multiplication table of 7
num = 7 
for i in range(1,11):
    result = num * i 
    print(num,"*",i,"=",result)
# 6. Count the digits in 987654
num = 987654
count = 0 
while num > 0:
    num = num // 10 
    count += 1
print(count)
# 7. Find the sum of digits of 12345
num = 12345
total = 0 

while num > 0:
    digit = num % 10
    total += digit 
    num = num // 10 
print(total)
# 8. Reverse 12345

# 9. Check whether 121 is palindrome
# 10. Check whether 17 is prime




