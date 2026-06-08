'''
7. Array Rotation Analyzer
==========================

Scenario

Rotate the array K times towards the right.

Requirements

* Read N and list elements from user
* Read K
* Rotate the array
* Display rotated array

Test Case 1

Input:
Array = [1, 2, 3, 4, 5]
K = 2

Output:
[4, 5, 1, 2, 3]

Test Case 2

Input:
Array = [10, 20, 30, 40]
K = 1

Output:
[40, 10, 20, 30]

---

===================================================================='''

l=[]
n = int(input("Enter size of arr: "))
arr = []
for i in range(n):
    print("Enter",i+1,"Number")
    x = int(input())
    l.append(x)
print(l)



s=l+l
r=int(input("enter the rotate"))
res=[]
for i in range(len(l)-r,len(s)-r):
    res.append(s[i])

print(res)
