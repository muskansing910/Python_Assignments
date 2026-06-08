'''4.
Find common elements in three sorted arrays.
Given three arrays sorted in increasing order. Find the elements that are common in all three arrays.
Note: can you take care of the duplicates without using any additional Data Structure?
Example 1:
Input:
n1 = 6; A = {1, 5, 10, 20, 40, 80}
n2 = 5; B = {6, 7, 20, 80, 100}
n3 = 8; C = {3, 4, 15, 20, 30, 70, 80, 120}
Output: 20 80
Explanation: 20 and 80 are the only
common elements in A, B and C.
'''
n1 = int(input("Enter size of arr1: "))
arr1 = []
for i in range(n1):
    arr1.append(int(input()))

n2 = int(input("Enter size of arr2: "))
arr2 = []
for i in range(n2):
    arr2.append(int(input()))

n3 = int(input("Enter size of arr3: "))
arr3 = []
for i in range(n3):
    arr3.append(int(input()))

f = False
prev = None

for i in arr1:
    if i != prev:
        for j in arr2:
            for k in arr3:
                if i == j and j == k:
                    print(i, end=" ")
                    f = True
                    prev = i

if f == False:
    print("No common element found")
