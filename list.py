# LISTS IN PYTHON

fruits = ["apple","banana","orange"]

print(fruits)


#APPEND

numbers = [1,2,3,4,5] 

numbers.append(6)
print(numbers) 


# REMOVE ITEM FOR LIST 

colors = ["red","blue","green","yellow"]

colors.remove("yellow")
print(colors)


# TAKE INPUT INTO LIST 

items = []

a = input("Enter first item: ")
b = input("Enter second item: ")

items.append(a)
items.append(b)

print(items)


#FIND LENGTH OF LIST 

names = ["siddiq","bob","mahesh"]

print(len(names))



#FIND LARGEST NUMBER IN A LIST 

numbers = [20,5,15,50,10]

print(max(numbers))


# FIND SMALLEST NUMBER IN  A LIST 

numbers = [20,3,5,10,2,15]

print(min(numbers))


#SUM OF LIST ITEMS 

numbers = [1,2,3,4,5]

print(sum(numbers))


# CHECK ITEM IN A LIST 

fruits = ["apple","banana","orange"]

print("apple" in fruits)


# LOOP THROUGH LIST

fruits = ["apple","banana","orange"]

for fruit in fruits:
    print(fruit)

