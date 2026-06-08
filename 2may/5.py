'''

5. Digit Alternating Sum System

A coding system calculates alternating sum of digits (add, subtract, add...).

Write a program to:

Traverse digits from left to right
Add first digit, subtract second, add third, and so on
Display final alternating sum
If result is positive → print Positive Pattern
Else → print Negative Pattern

Input:
1234

Output:
Result = -2
Negative Pattern

Input:
8642

Output:
Result = 8
Positive Pattern'''

num = input("Enter the number: ")

total = 0

# Traverse digits from left to right
for i in range(len(num)):
    digit = int(num[i])

    # Add for even index, subtract for odd index
    if i % 2 == 0:
        total = total + digit
    else:
        total = total - digit

print("Result =", total)

# Check positive or negative
if total > 0:
    print("Positive Pattern")
else:
    print("Negative Pattern")