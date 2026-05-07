'''1. Largest Digit in Number
A cybersecurity company checks numeric passwords used in smart lockers. To identify password strength, the system finds the highest digit present in the entered password. Higher digits indicate stronger variation in the password pattern.
Write a program to find the largest digit in a number using loops.

Input:
57294

Output:
Largest Digit = 9

'''
n=int(input("enter the number"))
max_digit=0
while n>0:
   lastDigit=n%10
   if lastDigit>max_digit:

      max_digit=lastDigit  
   n=n//10
print("largest digit = ",max_digit)