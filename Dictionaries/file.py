# Write a program to demonstrate working with dictionaries in python
a = dict(name = "Sanket" , age = 23 , Caste = "jat")
print(a)
b = a.items()
print(b)
print(f"Name : {a.get("name")}")

# Write a Program to create a dictionary from a sequence
keys = ["Name" , "Registration_NO" , "Age" , "Course"]
values = ["Sanket" , "24BCON2409" , 20 , "CSE"]
my_dict = dict(zip(keys,values))
print(my_dict)

# Write a Program to generate dictionary of numbers and their squares (i, i*i) from 1 to N
n = int(input("Enter the value upto which you want squares"))
d = {}
for i in range(1 , n+1):
    multi = i*i
    d.update({i:multi})
print(d)

''' Write a Program that determines and displays the number of unique characters in a string
entered by the user. For example, "Hello, World!" has 10 unique characters while "zzz"
has only one unique character. Use a dictionary to solve this problem.'''
stri = str(input("Enter a random name: "))
empty = {}
for i in stri:
    if i in empty:
        empty[i] +=1
    else:
        empty[i] = 1

unique_count = len(empty)
print(f"the unique character in {stri} are : {unique_count}")

'''Two words are anagrams if they contain all of the same letters, but in a different order.
For example, "evil" and "live" are anagrams because each contains one 'e', one 'I', one
'I', and one 'v'. Create a program that reads two strings from the user, determines
whether or not they are anagrams, and reports the result.'''
inp = str(input("enter first word: "))
inp1 = str(input("enter second word: "))
emp = {}
emp1 = {}
for i in inp:
    if i in emp:
        emp[i]+=1
    else:
        emp[i] = 1
for i in inp1:
    if i in  emp1:
         emp1[i]+=1
    else:
         emp1[i] = 1
if emp == emp1:
    print(f"{inp} and {inp1} are anagrams")
else:
    print(f"{inp} and {inp1} are not anagram")
