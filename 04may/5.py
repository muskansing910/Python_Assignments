'''
5.
Tech Number Checker

A number is called a Tech Number if:

It has even number of digits
Split it into two equal halves
Add both halves
Square the sum
If result equals original number → Tech Number

Write a program to:

Count digits
If digits are even, split the number
Find sum of both halves
Square the sum
Display intermediate values
Check and print result

Input:
2025

Output:
First Half = 20
Second Half = 25
Sum = 45
Square = 2025
Tech Number
'''
n=int(input("enter the number"))
n1=n
n_s=str(n)
len_n=len(n_s)
half_len=len_n//2
divisor = 10**half_len

first_half=n//divisor
print("First half = ",first_half)

second_half=n%divisor
print("second half = ",second_half)

sum=first_half+second_half
print("sum = ",sum)

sqr=sum**2
print("square = ",sqr)

if sqr==n:
   print("tech number")
else:
  print("not a tech number")
