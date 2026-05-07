'''7.
 Prime Sum Lucky Number

A lottery app checks if sum of digits is prime.

Write a program to:

- Find sum of digits
- If prime print Lucky Number
- Else Normal Number

Input:
4528

Output:
Sum = 19
Lucky Number

'''
n=int(input("enter number"))
sum=0
i=2
x=0
original=n
while n>0:
   rem=n%10
   sum=sum+rem
   n=n//10
print("Sum = ",sum) 

while i<original:
    if original%i==0:
       x=1
       break
    i+=1
if  sum==0:
     print("Lucky number")


