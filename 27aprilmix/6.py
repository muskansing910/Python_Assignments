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

'''

# Automorphic Number Checker

n=int(input("enter the number"))
sqr=n**2
temp_n=n
temp_square=sqr
flag=True
while temp_n>0:
    digit_n=temp_n%10
    digit_square=temp_square%10
   
    if digit_n !=digit_square:
      flag=False
      break
    temp_n=temp_n//10
    temp_square=temp_square//10
if flag==True:
    print("automorphic")
else:
    print("not ")