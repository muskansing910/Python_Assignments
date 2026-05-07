'''1. Product of Odd Numbers up to N

A puzzle game rewards players by multiplying odd numbers up to n.
Write a program using loops to find product of odd numbers.

Input:
5

Output:
15

'''

n=int(input("enter the number"))
sum=1
i=0
while i<=n:
     if i%2!=0:
        sum=sum*i
     i+=1
print("product of Odd Number Up to N",sum)