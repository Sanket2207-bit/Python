#Write a program to demonstrate different no. data types in python
a = 1.0
b = 2
c = "sanket"
d = True
print(type (a))
print(type (b))
print(type (c))
print(type (d))

# write a program to perform  different arithmetic operation on no in python
a1 = 5
b1 = 6
print(a1+b1)
print(a1*b1)
print(a1/b1)
print(a1-b1)

# write a program to create random no generator which generates random no b/w 1 and 6
import random 
print(random.randrange (1,7))

# write a program to swap two no andf display no before and after swapping interzer
a2 = 10
b2 = 20
print ("before swapping", a2,b2)
a2,b2 = b2,a2
print("after swapping" , a2,b2)

# write a program in python that calculate two volume of sphere with radius r entered by user
r = float(input("enter the radius of a sphere: "))
volume = 4/3 * 3.14 * r**2
print(volume)

