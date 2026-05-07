'''8.
 ATM Note Counter

A bank ATM dispenses ₹100 notes.

Write a program to:

- Read withdrawal amount
- Count how many ₹100 notes needed using loop

Input:
700

Output:
Notes = 7
'''
n = int(input("Enter the amount: "))
notes = 0

while n >= 100:
    n = n - 100
    notes += 1

print("Notes =", notes)