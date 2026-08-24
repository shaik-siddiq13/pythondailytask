# 1. Print numbers from 1 to N
def print_numbers(n):
    for i in range(1, n + 1):
        print(i)
print_numbers(10)

#2. Print even numbers from 1 to N
def even_numbers(n):
    for i in range(1,n + 1):
        if i % 2 == 0:
            print(i)
even_numbers(10)

#3. Print odd numbers from 1 to N
def odd_numbers(n):
    for i in range(1,n+1):
        if i % 2 != 0:
            print(i)
odd_numbers(10)

# 4. Find sum of numbers from 1 to N
def sum_numbers(n):
    total = 0 

    for i in range(1,n+1):
        total += i
    print(total)
sum_numbers(10)

#5. Find factorial of a number
def factorial(n):
    result = 1

    for i in range(1,n+1):
        result *= i
    print(result)
factorial(5)

#6. Print multiplication table
def multiplication_table(n):
    for i in range(1,11):
        print(n,"x",i,"=",n * i)
multiplication_table(5)

#7. Reverse a number
def reverse_number(num):
    reverse = 0 

    while num > 0:
        digit = num % 10 
        reverse = reverse * 10 + digit 
        num = num // 10 
    print(reverse)
reverse_number(12345)

#8. Count digits in a number
def count_digits(n):
    count = 0  

    while n > 0:
        count += 1
        n //= 10 
    print(count)
count_digits(12345)

#9. Find sum of digits
def sum_digits(n):
    total = 0 

    while n > 0:
        digit = n % 10 
        total += digit
        n //= 10 
    print(total)
sum_digits(12345)

#10. Swap two numbers
def swap(a,b):
    a,b = b,a

    print("a =",a)
    print("b =",b)
swap(10,20)

# generators
#1.Write a generator that yields numbers from 1 to 20, but only if they are even.
def even_numbers():
    for i in range(1,21):
        if i % 2 == 0:
            yield i 
for num in even_numbers():
    print(num)

#2.Create a generator that yields squares of numbers from 1 to 10 using a for loop.
def square_numbers():
    for i in range(1,11):
        yield i * i 

for num in square_numbers():
    print(num)

#3.Implement a generator that yields numbers divisible by 3 up to 30.
def divisible_by_3():
    for i in range(1,31):
        if i % 3 == 0:
            yield i 
for num in divisible_by_3():
    print(num)

#4.Write a generator that yields characters of a string, but skip vowels.
def character_without_vowels(text):
    vowels = "aeiouAEIOU"

    for char in text:
        if char not in vowels:
            yield char 
for ch in character_without_vowels("Hello World"):
    print(ch)

#5.Create a generator that yields Fibonacci numbers up to n using a while loop.
def fibonacci(n):
    a = 0 
    b = 1 

    while a <= n:
        yield a 
        a,b = b, a + b 
for num in fibonacci(50):
    print(num)

#6.Implement a generator that yields prime numbers less than 50 (use conditionals).
def prime_numbers():
    for num in range(2,50):
        is_prime = True

        for i in range(2,num):
            if num % i == 0:
                is_prime = False
                break 

        if is_prime:
            yield num

for n in prime_numbers():
    print(n)

a = {10, 20, 30}

a.discard(100)
print(a)

a = {10, 20, 30}

a.remove(20)
print(a)


d = {}

d.setdefault("name", "Siddiq")

print(d)

# if x in dictionary:
#     dictionary[x] += 1
# else:
#     dictionary[x] = 1

def remove_duplicates(numbers):
    return list(dict.fromkeys(numbers))
print(remove_duplicates([1,2,2,4,3,5,6,7,7,8,9,9,5]))

def remove_duplicates(numbers):
    return list(set(numbers))

print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))


#7.Write a generator that yields numbers from 1 to 10, but stops if the number is greater than 7.
def number():
    for i in range(1,11):
        if i > 7:
            break 
        yield i 

for num in number():
    print(num)

#8.Create a generator that yields odd numbers up to 15 using if conditions.
def odd_numbers():
    for i in range(1,16):
        if i % 2 != 0:
            yield i
for num in odd_numbers():
    print(num)


#9.Implement a generator that yields factorials of numbers from 1 to 5.
def factorial():
    fact = 1 

    for i in range(1,6):
        fact = fact * i 
        yield fact 

for num in factorial():
    print(num)

#10.Write a generator that yields multiples of 5 up to 50.
def multiples_of_5():
    for i in range(5,51,5):
        yield i 

for num in multiples_of_5():
    print(num)

#11.Create a generator that yields numbers from 1 to n, but only if they are not divisible by 2.
def odd_numbers(n):
    for i in range(1,n+1):
        if i % 2 != 0:
            yield i 

for num in odd_numbers(10):
    print(num)

#12.Implement a generator that yields the running sum of numbers in a list.
def running_sum(numbers):
    total = 0 

    for num in numbers:
        total = total + num 
        yield total

numbers = [10,20,30,40]

for value in running_sum(numbers):
    print(value)

#13.Write a generator that yields binary representations of numbers from 1 to 10.
def binary_numbers():
    for i in range(1,11):
        yield bin(i)

for value in binary_numbers():
    print(value)

#14.Create a generator that yields elements of a list, but skips duplicates.
def unique_elements(numbers):
    seen = set()

    for num in numbers:
        if num not in seen:
            seen.add(num)
            yield num 

numbers = [1,2,2,3,4,4,3,5,1]

for num in unique_elements(numbers):
    print(num)

#15.Implement a generator that yields rows of Pascal’s Triangle up to n.
def pascal_triangle(n):
    row = [1]

    for i in range(n):
        yield row 

        new_row = [1]

        for j in range(len(row) - 1):
            new_row.append(row[j] + row[j + 1])

        new_row.append(1)
        row = new_row

for row in pascal_triangle(5):
    print(row)


num = int(input("enter your number"))

if num < 18:
    print("eligible")
else:
    print("NO")


file = open(r"C:\Users\user\Downloads\data.txt", "r")

content = file.read()

print(content)

file.close()

# Decorators
#1.Write a decorator that prints "Function is starting" before running a function.
def my_decorator(func):

    def wrapper():
        print("Function is starting")
        func()
    return wrapper

@my_decorator
def hello():
    print("Hello Python")

hello()

#2.Create a decorator that prints "Function has ended" after running a function.
def decorator(func):

    def wrapper():
        func()
        print("Function has ended")

    return wrapper
@decorator
def hello():
    print("Hello Python")

hello()

# 3.Implement a decorator that prints the arguments passed to a function using a loop.
def decorator(func):

    def wrapper(*args):
        print("Arguments Passed:")

        for arg in args:
            print(arg)

        return func(*args)
    return wrapper

@decorator
def add(a,b,c):
    return a + b + c

print(add(10,20,30))

#4.Write a decorator that checks if the input number is positive before running a function.
def check_positive(func):

    def wrapper(num):
        if num > 0 :
            return func(num)
        else:
            print("Number is not positive")

    return wrapper
@check_positive
def square(num):
    print("square:",num * num)

square(5)
square(-3)

#5.Create a decorator that runs a function twice using a for loop.
def run_twice(func):

    def wrapper():
        for i in range(2):
            func()

    return wrapper

@run_twice
def hello():
    print("Hello Python")

hello()











