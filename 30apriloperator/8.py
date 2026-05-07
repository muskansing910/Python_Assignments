'''8.
Trimorphic Number Analyzer

A coding system checks cube-based patterns.

A Trimorphic Number:
Cube of number ends with the same number.

Example:
4³ = 64

Write a program to check Trimorphic Number.

Input:
4

Output:
Trimorphic Number

'''

n=int(input("enter the number"))
cube= n*n*n
#while cube>0:
rem=cube%10
if rem==n:
   print("trimorohic number")
else :
   print("not a trimorphic number")