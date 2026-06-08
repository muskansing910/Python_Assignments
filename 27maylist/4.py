'''4.
Palindrome Number List Checker
Scenario

A system checks lucky numbers which are palindromes.

Requirements
Check palindrome numbers
Store palindrome numbers in list
Count palindrome numbers
Find largest palindrome
Sort palindrome list
Test Cases

Input:
[121, 131, 20, 44, 55, 100]

Output:

Palindromes: [121, 131, 44, 55]
Count: 4
Largest: 131
Sorted: [44, 55, 121, 131]'''



n = int(input("Enter the size of list: "))
arr = []

for i in range(n):
    x = int(input("Enter the numbers: "))
    arr.append(x)

print(arr)

palindrome = []
count = 0

for num in arr:
    rev = 0
    temp = num

    while num > 0:
        rem = num % 10
        rev = rev * 10 + rem
        num = num // 10

    if rev == temp:
        count += 1
        palindrome.append(temp)

print("Palindromes:", palindrome)
print("Count:", count)

if len(palindrome) > 0:
    largest = palindrome[0]

    for i in palindrome:
        if i > largest:
            largest = i

    print("Largest:", largest)
else:
    print("Largest: Not Available")

palindrome.sort()
print("Sorted:", palindrome)