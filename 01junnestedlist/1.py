'''1.
 Second Largest Unique Number
Scenario

A sports academy stores athlete scores in a list.

Find the second largest unique score.

Requirements
Read N and list elements from user
Find second largest unique number
If not available, display a message
Test Case

Input:

[10, 20, 30, 40, 40]

Output:

Second Largest = 30
'''
n=int(input("enter the size :"))
arr=[]
for i in range(n):
   arr.append(int(input()))
print(arr)

max1=0
for i in arr:
   if i>max1:
          
       max2=max1
       max1=i

    
print(max2)