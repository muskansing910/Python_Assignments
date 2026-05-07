'''
4.Unique Digit Security Scanner

A smart locker accepts only numbers whose all digits are unique.

Write a program using for-else loop to:

- Check every digit
- If any repeated digit found reject
- Else accept

Input:
57294

Output:
Valid Unique Code
'''
n=input("Enter Number:")#122
seen=" "
for digits in n:#1
     if digits in seen:
         print("InValid Unique Code")
         break
     seen+=digits
else:
     print("Valid Unique Code")
