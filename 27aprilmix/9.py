'''
9.Step Difference Number Analyzer

A mathematics research center studies hidden patterns inside numbers.
For every entered number, the system compares adjacent digits step by step.

Write a program to:

Find the absolute difference between every pair of adjacent digits
Display all step differences
Find the sum of all step differences
Find the largest step difference
If the sum of step differences is divisible by the number of digits, print Balanced Number
Otherwise print Unbalanced Number

Use loops wherever required.

Input:
57294
Output:
Step Differences: 2 5 7 5
Sum = 19
Largest = 7
Unbalanced Number'''

'''
Step Difference Number Analyzer

A mathematics research center studies hidden patterns inside numbers.
For every entered number, the system compares adjacent digits step by step.

Write a program to:

Find the absolute difference between every pair of adjacent digits
Display all step differences
Find the sum of all step differences
Find the largest step difference
If the sum of step differences is divisible by the number of digits, print Balanced Number
Otherwise print Unbalanced Number

Use loops wherever required.

Input:
57294
Output:
Step Differences: 2 5 7 5
Sum = 19
Largest = 7
Unbalanced Number
'''

n = input("Enter number: ")

sum_diff = 0
largest = 0

print("Step Differences:", end=" ")

# Traverse adjacent digits
for i in range(len(n) - 1):

    d1 = int(n[i])
    d2 = int(n[i + 1])

    diff = abs(d1 - d2)

    print(diff, end=" ")

    sum_diff = sum_diff + diff

    if diff > largest:
        largest = diff

print()

print("Sum =", sum_diff)
print("Largest =", largest)

# Check balanced or unbalanced
if sum_diff % len(n) == 0:
    print("Balanced Number")
else:
    print("Unbalanced Number")