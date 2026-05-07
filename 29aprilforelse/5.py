'''
5.Number Stability Analyzer

A science lab studies whether digits are in increasing order.

Write a program using for-else loop:

- If every next digit is greater than previous print Stable Number
- Else Unstable Number

Input:
12359

Output:
Stable Number


n=int(input("enter the number"))
previous=0
rev=0
while n>0:
    rem=n%10
    rev=rev*10+rem
    n=n//10
print("rev = ",rev)
while rev>0:
    rem1=rev%10
    if rem1>previous:
        previous=rem1
        print("Stable Number")
        break
    rev=rev//10

else:
    print("unstable Number")
    '''

n = input("Enter the number: ")
previous = -1
for char in n:
    digit = int(char)
    if digit <= previous:
        print("Unstable Number")
        break
    previous = digit
else:
    print("Stable Number")
