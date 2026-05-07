'''4.
1. Digit Gap Consistency Checker

A number analysis system checks whether the gap between digits follows a consistent pattern.

Write a program to:

Find the absolute difference between first two digits
Compare this difference with all next adjacent digit differences
If any difference is not equal to the first difference, stop using break
Display:
- Initial gap
- Whether all gaps are same or not

Input:
8642

Output:
Initial Gap = 2
Consistent Pattern

Input:
97531

Output:
Initial Gap = 2
Consistent Pattern

Input:
5321

Output:
Initial Gap = 2
Pattern Break Detected'''


n = int(input("Enter the number: "))

d1 = n % 10
n //= 10
d2 = n % 10
gap = abs(d1 - d2)

print("Initial Gap =", gap)

prev_digit = d2
while n > 10:  
    n //= 10
    current_digit = n % 10
    
    if abs(prev_digit - current_digit) != gap:
        print("Pattern Break Detected")
        break
    prev_digit = current_digit
else:
    print("Consistent Pattern")
