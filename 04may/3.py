'''3.
Digit Neighbor Sum Analyzer

A system analyzes the relationship between a digit and its immediate neighbors.

Write a program to:

Traverse digits from left to right (ignore first and last digit)
For each digit, calculate sum of its adjacent digits
Check if current digit is equal to the sum of its neighbors
Display such digits
Count how many such digits exist
If none found → print No Matching Digit
Else → print Neighbor Sum Pattern Found

Input:
121314

Output:
Matching Digits: 2 3
Count = 2
Neighbor Sum Pattern Found'''

n = input("enter the number = ")
n = n.strip()
len_n = len(n)
count = 0
matching_str = ""

for i in range(1, len_n - 1):
    left = int(n[i-1])
    curr = int(n[i])
    right = int(n[i+1])
    if curr == left + right:  # Note: curr == sum(neighbors)
        if matching_str:
            matching_str += " "
        matching_str += n[i]
        count += 1

if count == 0:
    print("No Matching Digit")
else:
    print("Matching Digits:", matching_str)
    print("Count =", count)
    print("Neighbor Sum Pattern Found")