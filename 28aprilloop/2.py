'''2. Next Prime ID Generator

A multinational company auto-generates employee IDs in numeric sequence.
 Due to internal policy, only prime numbered IDs are assigned to new premium employees.

The HR manager enters the current last issued ID, and the software must search forward to find the next available prime number ID.

Write a program to find the first prime number after n.

Input:
14

Output:
Next Prime = 17

'''
n = int(input("Enter the value: "))

num = n + 1

while True:
    i = 2
    is_prime = 1   # assume prime

    while i <= num // 2:
        if num % i == 0:
            is_prime = 0
            break
        i += 1

    if is_prime == 1:
        print("Next Prime =", num)
        break

    num += 1