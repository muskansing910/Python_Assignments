'''7. Power of a Number
A scientific calculator app is used by engineering students for repeated multiplication operations. It should calculate the value of a number raised to a given power.
Write a program to calculate n raised to power p using loops.

Input:
2 5

Output:
32

'''
n=int(input("enter the number"))
m=int(input("enter the number to be powered"))

for i in range(1,m+1):
    power=n**i
print(power)