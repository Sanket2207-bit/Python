# write a program to check wheater an enterted year leap or not
year = int(input("enter a year: "))

if (year%400==0 and year>=0) or (year%4 == 0 and year %100 !=0):
    print(f" {year} is a leap year")
elif(year<=0):
    print("please enter correct year")
else:
    print(f"{year} is not a leap year")

#write a program to find the largest among 3 no
a = int(input("enter value of a: "))
b = int(input("enter value of b: "))
c = int(input("enter value of c: "))
if (a>=b and b>=c):
    print("a is the largest")
elif(a<=b and b>=c):
    print("b is greatest")
else:
    print("c is greatest")

#write a program to check if the entered no is armstrong or not
num = int(input("Enter a no: "))
order = len(str(num))
temp = num
sum = 0
while temp>0:
    digit = temp%10
    sum += digit**order
    temp //=10

if(num == sum):
    print(f"{num} is a armstrong no")
else:
    print(f"{num} is not a armstrong no")

# write a program that reads roll no and also indictaes if the no is even or odd
roll = int(input("Enter the last four digit of you Roll No: "))
if(roll %2 == 0):
    print(f"The roll no {roll} is an even roll no.")
else:
     print(f"The roll no {roll} is a odd roll no.")

""" Let us say a teacher decided to give grades to her students as follows:
a) Mark greater than or equal to 80: Excellent
b) Mark greater than or equal to 65 but less than 80: Good
c) Mark greater than or equal to 50 but less than 65: Pass
d) Mark less than 50: Fail
Write a program in python to print a grade according to a student's mark with multiple if
statements """

no = int(input("Enter your marks: "))
if(no >=80 and no<=100):
    print("Excellent")
elif(no>=100):
    print("Please enter you marks between 1 to 100")
elif(no<80 and no >=65):
    print("Good")
elif(no<65 and no>=50):
    print("Pass")
else:
    print("Fail")
    
