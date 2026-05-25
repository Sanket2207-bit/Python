#The union() method allows you to join a set with other data types, like lists or tuples
# The  | operator only allows you to join sets with sets, and not with other data types like you can with the  union() method.

# ⁠Take two sets from the user and find their union
set1 = {"Sanket" , "Harsh", "Rishabh"}
set2 = {"Bobby" , "Harsh" , "Binod"}
set3 = set1.union(set2)
print(set3)

# ⁠Find common elements between two sets
s1 = {1 ,2 , 3, 4}
s2 ={2,3}
s3 = s1.intersection(s2)
print(s3)

# ⁠Find elements present in set A but not in set B.
se1 = {1,2,3,4,5,6}
se2 = {2,3,1}
se3 = se1.difference(se2)
print(se3)

# ⁠Find elements that are in either of the sets but not in both
es1 = {1,2,3,4,5,6,7,8}
es2 = {1,2,3,11,32}
es3 = es1.union(es2)
es4 = es1.intersection(es2)
es5 = es3.difference(es4)
print(es5)

# ⁠ ⁠Given a list, remove duplicates using sets and print the result
lst = [1,2,3,4,3,2,1,2,3]
ets = set(lst)
print(ets)

# ⁠Check whether one set is a subset of another
e1 = {1,2,3,4,5,6}
e2 = {1,2,3}
e3 = e2.issubset(e1)
print(e3)

# Find the largest and smallest elements in a set
t1 = {1,2,3,4}
small = min(t1)
large = max(t1)
print(large)
print(small)

# ⁠Take a string and count how many unique vowels are present using a set
string = str(input("Enter a word/sentence: "))
vowels = {'a' , 'e', 'i', 'o', 'u'}
unique = set(string.lower()).intersection(vowels)
print(f"No of unique vowels in {string} are: {len(unique)}")

# Given three sets, find elements common to all
ts1 = {1,2,3,4,5}
ts2 = {2,3,4,5,6}
ts3 = {3,4,5,6,7}
ts4 = ts1.intersection(ts2,ts3)
print(f"The element common in set1 , set2 and set3 is: {ts4}")

# Create a set containing squares of numbers from 1 to 10.
sett1 = set()
for i in range(1,11):
    sett1.add(i*i)
print(sett1)
