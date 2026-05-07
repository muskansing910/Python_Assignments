'''5.

Automorphic Number Lock

A high-security digital locker validates access codes using a special mathematical rule.

When a user enters a numeric code, the system squares the number and checks whether the last digits of the square match the original number.
 If it matches, the code is considered valid.

An Automorphic Number is a number whose square ends with the same number.

Task:
Write a Python program to check whether a given number is an Automorphic Number or not.

Example:
Input:
25

Output:
Automorphic Number
'''
'''
n = int(input("Enter the number: "))
square = n * n

# Find how many digits are in n
temp = n
count = 0
if n == 0: 
    count = 1
else:
    while temp > 0:
        count += 1
        temp //= 10

# Get the last 'count' digits of the square
# For example, if n is 25, count is 2. square % (10^2) = 625 % 100 = 25.
if square % (10**count) == n:
    print("Automorphic Number")
else:
    print("Not an Automorphic Number")
'''

n = int(input("Enter the number: "))
square = n * n

s_n = str(n)
s_square = str(square)

if s_square.endswith(s_n):
    print("Automorphic Number")
else:
    print("Not an Automorphic Number")
