'''
5.
Palindrome Number Range Checker

A barcode verification system checks for palindrome numbers within a specific range.
The user enters starting and ending numbers.
The system displays all palindrome numbers using nested loops.

Input:
Enter starting number: 100
Enter ending number: 200

Output:
Palindrome Numbers are:
101
111
121
131
141
151
161
171
181
191'''


x=int(input("enter starting number: "))
y=int(input("enter ending number: "))
n=x
for i in range(x,y+1):
    n=i
    rev=0
    while i>0:
       rem=i%10
       rev=rev*10+rem
       i=i//10
    if rev==n:
       print(rev)
     
