'''1. Adjacent Digit Difference Analyzer

A system analyzes differences between consecutive digits in a number.

Write a program to:

Find the difference between every pair of adjacent digits
Display all differences
Count how many differences are even
Find the largest difference
If all differences are same → print Uniform Difference
Else → print Non-Uniform Pattern

Input:
84261

Output:
Differences: 4 2 4 5
Even Differences Count = 3
Max Difference = 5
Non-Uniform Pattern
'''
n=int(input("enter the value"))
diff=0
count=0
prevdiff=0
maxDiff=0
i=0
rev=0
found=0
while n>9:
 
    r1=n%10
    n=n//10
    r2=n%10
 
    diff=abs(r2-r1)
    print("diff = ",diff,end=" ")
    
    if maxDiff<diff:
       maxDiff=diff

    if diff%2==0:
        count+=1

    if diff==prevdiff:
       found=1
     
    prevdiff=diff
print("/neven difference count = ",count)
print("Max difference = ",maxDiff)
if found==1:
   print("uniform pattern ")
else:
   print("non uniform pattern ")

    