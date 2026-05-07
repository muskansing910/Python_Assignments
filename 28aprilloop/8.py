'''8. Largest Smallest Sum Prime Checker

A number analyzer finds largest and smallest digit.

Write a program to:

- Find largest digit
- Find smallest digit
- Find sum of both
- Check whether sum is Prime or Not

Input:
57294

Output:
Largest = 9
Smallest = 2
Sum = 11
Prime

'''
import math
n=int(input("enter the number"))
largest=0
original=n


while n>0:
   rem=n%10
   if rem>largest:
      largest=rem
   n=n//10
print("largest = ",largest)
smallest=9
while original>0:
   rem1=original%10
   if smallest>rem1:
      smallest=rem1
   original=original//10
print("smallest= ",smallest)

sum=smallest+largest
print("sum = ",sum)

i=2
x=0
while i<=int(math.sqrt(sum)):
    if sum%i==0:
       x=1
       break
    i+=1
if x==0: 
  print("prime")
else: 
  print("non prime")
       





