#Write a program to demonstrate various tuple operations in python.
a = ("apple", "Banana" , "Aam")
b = ("Sev", "Pineapple")
print(a)
print(b)
comb = a+b
print(comb)
print(a.index("Aam"))
print(a[1:2])
print(comb.count("Sev"))

# Write a program to find the size of a tuple
c = (20,12,3,4,2,1,3,5)
print(len(c))

# Write a program to find the maximum and minimum K elements in a tuple
d = (1,0,22,3,4,5,6,1111,89)
small = min(d)
large = max(d)
print(small)
print(large)

# Write a program to create a list of tuples from given list having number and its cube in each tuple
list = [1,2,3,4,5]
for i in list:
    cube = i**3
    print(cube)