#⁠ ⁠Write a program to demonstrate various list operations in python.
a = ["sanket" , 23 , "jecrc" , 8.15 , True]
print(a)

#Write a program to find even numbers from a list 
b = [1,2,3,4,5,6,7,8,9,10]
for i in b:
    if(i%2)==0:
        print(i)
        
#Write a program to interchange first and last element of a list 
c = [1,2,3,4,5,6]
temp = c[0]
c[0] = c[-1]
c[-1] = temp
print(c)

#Write a program to turn every item of a list into its square 
d = [1,2,3,4,5]
square = [ ]
for i in d:
    square.append(i*i) # we cant use square = i*i because its overwriting the empty list we create in square 
    #instead we can use append because it add the element inside the list   
print(square)

#⁠Write a program to replace list’s item with new value if found  
f = [1, 2, 3, 4, 5, 6, 7]
l1 = int(input(f"Enter the no you want to search from the list {f}: "))
if l1 in f:
    new_value = int(input(f"Enter the no you want to replace {l1} with: "))
else:
    print(f"{l1} is not in the predefined list")
    exit()
for i in range(len(f)):
    if f[i] == l1:
        print(f"{l1} found at indexes : {i}")
        f[i] = new_value
print("Updated list: ")
print(f)

#Write a program to find the position of minimum and maximum elements of a list
e = [1, 5, 2, 21, 88, 92]
for i in range(len(e)):
   if e[i] == min(e):
       print(i)
   if e[i] == max(e):
    print(i)

# ⁠Write a program to find the cumulative sum of elements of a list
#Method 1
lst = [1,2,3,4,5,6]
total = sum(lst)
print(total)
# Method 2
lst1 = [1,2,3,4,5,6]
total = 0
for i in lst1:
    total +=i
print(total)

'''⁠Write a program that reads integers from the user and stores them in a list. Your program  
should continue reading values until the user enters 0. Then it should display all of the  
values entered by the user (except for the 0) in order from smallest to largest, with one  
value appearing on each line'''
lt = []
while True:
    a = int(input("Please enter the value: "))
    if a==0:
        break
    lt.append(a)
    print("Values entered so far: ")
    print(f"{lt}") 
lt.sort()
print(lt)

'''Write a program that reads integers from the user and stores them in a list. Use 0 as a  
sentinel value to mark the end of the input. Once all of the values have been read your  
program should display them (except for the 0) in reverse order'''
ltr = []
while True:
    a = int(input("Enter the Values: "))
    if a ==0:
        break
    ltr.append(a)
    print("Value entered so far: ")
    print(ltr)
reversed_ltr =ltr[::-1]
print(reversed_ltr)