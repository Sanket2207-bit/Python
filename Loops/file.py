# Write a program to find factorial of a no
a = int(input("Enter the no: "))
factorial = 1
for i in range (1 , a+1):
    factorial *= i # it can also be written as factorial = factorial*i
print(f"The factorial of {a} is {factorial}")

# write a program that print prime no less than 20
print("Prime no less that 20 are : ")
for num in range (2,20):
    for i in range (2 , num):
        if(num%i)==0:
            break
    else:
        print(num)
        
 # multiplication table of any no
b = int(input("Enter the no: "))
temp = b
for i in range(1,11):
    ans = temp*i
    print(ans)
    b = temp

# check weather a no is palindrome or not
c = input("Enter the no: ")
c = c.lower()
reversed_text = ""
for char in c:
    reversed_text = char + reversed_text
if reversed_text == c:
        print(f"{c} is a palindrome")
else:
         print(f"{c} is not a palindrome")

# print star pattern using nested loops
a = int(input("Enter the no of time you want star to get print: "))
for i in range (1,a+1):
    for j in range(i):
        print("*" , end = "")
    print()
    
for i in range (a-1 , 0 , -1):
    for j in range(i):
        print("*" , end = "")
    print()
    
# Star pattern. without nested loops
a = int(input("Enter the no of time you want star to get print: "))
for i in range (1,a+1):
    print("*" * i)
for i in range (a-1 , 0 , -1):
    print("*" *i)
   
# fibonacci series using loop
a = int(input("Enter your no: "))
purana_sum = 1
previous_sum = 0
for i in range(1 ,a+1):
     sum =  previous_sum + purana_sum 
     print(sum)
     previous_sum = purana_sum
     purana_sum = sum
     
