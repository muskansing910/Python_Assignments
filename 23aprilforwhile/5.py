'''
5. Palindrome Check
A number plate is considered special if it reads the same forward and backward. Such numbers are called palindromes.
Write a program to **check whether a given number is a palindrome using loops**.

Input: 121
Output: Palindrome

---
'''
n = int(input("Enter a number: "))
original = n  
reverse = 0

while n > 0:
    remainder = n % 10          
    reverse = (reverse * 10) + remainder  
    n = n // 10                 

if original == reverse:
    print("Palindrome")
else:
    print("Not a Palindrome")
    