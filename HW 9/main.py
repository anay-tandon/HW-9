x = set(input("Enter a string: ").lower())
count = 0

for char in x:
    if char.isalpha():
        count += 1

if count == 26:
    print("The string is a pangram.")
else:
    print("The string is not a pangram.")