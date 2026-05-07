'''8. Count Multiples of 5 Between Two Numbers
A supermarket gives coupons to customers whose token numbers are multiples of 5. The manager enters a token range and wants to know how many eligible token numbers exist.
Write a program to count numbers divisible by 5 between two given numbers using loops.

Input:
1 20

Output:
Count = 4
'''
n=int(input("enter the first number"))
m=int(input("enter the second number "))
count=0
while n <= m:
    if n%5==0:
       count+=1
    n+=1
print(count)

'''n = int(input("Enter the first number: "))
m = int(input("Enter the second number: "))

count = 0

while n <= m:
    if n % 5 == 0:
        count += 1
    n += 1

print("Count =", count)'''