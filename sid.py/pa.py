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


