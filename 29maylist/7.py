'''
7.
Factory Production – Factorial Expansion List

Problem Statement

A factory produces items where production capacity is defined using factorial growth.

Given a list of numbers, replace each number with its factorial value.

Then perform analysis on the resulting list.

Tasks:

Convert each element to factorial
Find sum of all factorial values
Find maximum factorial value
Count how many factorial values are even

Input:
A list of integers

Example 1

Input:
[3, 4, 5]

Processing:
3! = 6
4! = 24
5! = 120

Output:
[6, 24, 120]
Sum = 150
Max = 120
Even Count = 3'''
 
n = int(input("Enter size: "))

print("Enter elements one by one:")
num = []

for i in range(n):
    num.append(int(input()))

print("Input List:", num)

fact_list = []
total = 0
even_count = 0

for i in num:
    product = 1

    for j in range(1, i + 1):
        product *= j

    fact_list.append(product)
    total += product

    if product % 2 == 0:
        even_count += 1

print("Factorial List:", fact_list)

largest = fact_list[0]
for i in fact_list:
    if i > largest:
        largest = i

print("Sum =", total)
print("Max =", largest)
print("Even Count =", even_count)