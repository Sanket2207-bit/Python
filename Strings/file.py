#Write a program to create, concatenate and print a string and accessing sub-string from a given string.
a = 'Hello'
b = 'Guys'
print(a + " " + b)
if"java" not in a:
    print("Java is not in a")
    
# Length of a string
c = 'sanket'
print(len(c))

#Write a Program to check whether a string is palindrome or not.
d = 'asdsa'
if d == d[::-1]:
    print("its a palindrome")
else:
    print("Its not a palindrom")

#Write a Program to count all letters, digits, and special symbols from a given string.
e = 'Sanjhaket24@'
e.lower()
letter = 0
digit = 0
special = 0
for i in e:
    if i.isalpha():
        letter +=1
    elif i.isdigit():
        digit+=1
    else:
        special+=1
print(f"Letters , {letter}")
print(f"Digits , {digit}")
print(f"Special , {special}")

reg = "24BCON2309"
total = 0
count = 0
for i in reg:
    if i.isdigit():
        total += int(i)
        count += 1
average = total / count
print("Sum =", total)
print("Average =", average)
