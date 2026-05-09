'''
2.
Perfect Number Analyzer

A mathematics research system analyzes special numbers within a given range.
The user enters a starting number and ending number.
The system checks every number in that range and displays all Perfect Numbers using nested loops.

(A Perfect Number is a number whose sum of proper divisors is equal to the number itself.)

Input:
Enter starting number: 1
Enter ending number: 1000

Output:
Perfect Numbers are:
6
28
496'''

x=int(input("enter starting number: "))
y=int(input("enter ending number: "))
n=x
for i in range(x,y+1):
    j=1
    sum=0
    while j<i:
        if i%j==0:
           sum=sum+j
        j+=1
    if sum==i:
       print(i)
    