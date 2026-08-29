for i in range(1,11):
    print(i)

for i in range(1,21):
    if i % 2 == 0:
        print(i)

for i in range(1,21):
    if i % 2 != 0:
        print(i)

total = 0 

for i in range(1,11):
    total = total + i 
print(total)

n = int(input("Enter number:"))

for i in range(1,11):
    print(n, "*", i, "=", n * i)


text = input("Enter a string:")

count = 0 

for ch in text:
    if ch in "aeiou":
        count += 1
print("Vowels:",count)