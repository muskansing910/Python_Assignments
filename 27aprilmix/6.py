'''
6. Automorphic Number Checker

A digital security company designs smart lockers that open only for special self-matching numeric codes. When a user enters a number, the system squares the number and checks whether the result ends with the same digits as the original code. If yes, the locker grants access.

An automorphic number is a number whose square ends with the same number.

Example:
25² = 625

Write a program using loops to check whether the entered number is an Automorphic number.

Input:
25

Output:
Automorphic Number

#square % (10^digits) == number

n=int(input("enter the number"))

square=n**2
count=0
while n>0:
   rem=n%10
   count+=1
   n=n//10

last_digit= square%(10**count)==n:
   print("automorphic")'''

# Automorphic Number Checker

num = int(input("Enter the number: "))


square = num**2
temp = num
count = 0
while temp > 0:
    count += 1
    temp = temp // 10


last_digits = square % (10**count)

if last_digits == num:
    print(f"{num} is an Automorphic Number ({num}² = {square})")
else:
    print(f"{num} is not an Automorphic Number ({num}² = {square})")
