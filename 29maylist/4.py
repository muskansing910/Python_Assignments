'''
4.
Problem: Sum of Leaders in an Array After Filtering Invalid Data (Python)
Definition
A company collects daily performance scores of employees. However, the dataset may contain invalid entries.
An element is called a leader if:
It is greater than all elements to its right side
The element must be valid, i.e., it should not be:
Negative number
Zero

Rightmost valid element is always considered a leader.

Input Format
First line → integer n
Second line → n space-separated integers

Output Format
Single integer → sum of all valid leader elements
If no valid elements exist → return -1

Rules
Before finding leaders:

Ignore all negative values and zeros
Work only on positive numbers
Then find leaders from the filtered sequence

Test Case 1

Input:
8
16 0 17 4 -3 3 5 2

Processing:
Filtered array:
[16, 17, 4, 3, 5, 2]

Leaders:
[17, 5, 2]

Output:
24

Test Case 2

Input:
6
-1 0 -5 0 -2 -3

Output:
-1

Test Case 3

Input:
5
10 20 30 40 50

Processing:
Filtered array:
[10, 20, 30, 40, 50]

Leaders:
[50]

Output:
50
'''
n = int(input("Enter the size of list: "))

print("Enter all elements one by one:")
arr = []

for i in range(n):
    arr.append(int(input()))

print(arr)

# Filter positive numbers only
filtered = []

for i in arr:
    if i > 0:
        filtered.append(i)

if len(filtered) == 0:
    print(-1)

else:
    leader = []

    for i in range(len(filtered)):
        isleader = True

        for j in range(i + 1, len(filtered)):
            if filtered[i] < filtered[j]:
                isleader = False
                break

        if isleader:
            leader.append(filtered[i])

    total = 0

    for i in leader:
        total += i

    print("Filtered Array =", filtered)
    print("Leaders =", leader)
    print("Sum =", total)
         