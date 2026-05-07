'''
2. Smallest Digit in Number
A manufacturing company prints serial numbers on products. During quality testing, the scanner needs to detect the smallest digit in the serial number to verify coding standards.
Write a program to find the smallest digit in a number using loops.

Input:
57294

Output:
Smallest Digit = 2

n=int(input("enter the number"))
#smallest=n%10
while n>0:
    last=n%10
    if last<smallest:
       smallest=last
    n=n//10
print("Smallest Digit = ",smallest)
'''

n=int(input("enter the number"))
smallest=10
while n>0:
    rem=n%10
    if rem<smallest:
       smallest=rem
    n=n//10
print("smallest = ",smallest)