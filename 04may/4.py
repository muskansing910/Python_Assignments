'''
4.Digit Gap Analyzer

A system analyzes the gap between consecutive digits.

Write a program to:

Traverse digits from left to right
Find the absolute difference between current digit and next digit
Display each difference
Count how many differences are greater than 2
Find the maximum difference
If all differences ≤ 2 → print Smooth Number
Else → print Irregular Pattern

Input:
86421

Output:
Differences: 2 2 2 1
Count (>2) = 0
Max Difference = 2
Smooth Number'''

n=input("enter the number")
count=0
max_diff=0
diff1=[]
for i in range(len(n)-1):
    curr=int(n[i])
    next=int(n[i+1])
    diff=abs(next-curr)
    print("differences = ",diff,end="")
    
    if diff>2:
       count+=1
    if max_diff < diff:
       max_diff=diff
else:
    print("count (>2) = ",count)
    print("max difference = ",max_diff)

if count==0:
   print("smooth number")
else:
  print("irregular pattern ")