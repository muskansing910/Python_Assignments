'''3. Composite Number Detector

A product testing company labels batch numbers as risky if they have more than two factors. Such numbers are known as composite numbers and indicate repeated grouping patterns.

The quality control officer enters a batch number, and the software checks whether it is Composite or Not.

Write a program to check whether a number is Composite or Not.

Input:
12

Output:
Composite Number

'''
import math
n=int(input("enter the number"))
i=2
x=0
while i<int(math.sqrt(n)):
   if n%i==0:
      x=1
      break
   i+=1
if x==0:
   print("number is not composite")
else :
   print("number is composite")