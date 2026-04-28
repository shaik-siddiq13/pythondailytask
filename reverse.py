text = input("Enter text: ")
rev = ""

for ch in text:
    rev = ch + rev

print("Reverse:", rev)