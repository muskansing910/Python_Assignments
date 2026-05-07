'''
**10. Even Numbers Between Two Numbers**
A teacher wants to assign only even roll numbers for a special activity. The system should display all even numbers between two given numbers.
Write a program to **display all even numbers between two numbers using loops**.

Input: 10, 20
Output: 10 12 14 16 18 20

---
'''
n,m=map(int,input("enter any two number").split(","))

if n%2==0:
    for i in range(n,m+1,2):
       print(i)
else:
   n+=1
   for i in range(n,m+1,2):
      print(i)
