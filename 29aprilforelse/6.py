'''6.
Next Prime Cabin Number Generator

A luxury hotel gives only prime numbered cabins to VIP guests.

Manager enters the last allotted cabin number.
System must find the next available prime cabin number.

Write a program using loops.

Input:
24

Output:
Next Prime Cabin = 29
'''
n = int(input("Enter the number: "))
next_num = n + 1

while True:
    for i in range(2, int(next_num ** 0.5) + 1):
        if next_num % i == 0:
            break
    else:
        print("Next Prime Cabin =", next_num)
        break
    next_num += 1

