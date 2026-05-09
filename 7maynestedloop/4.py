'''
4.
Armstrong Number Finder

A digital number analysis system checks for Armstrong numbers within a range.
The user enters starting and ending numbers.
The system finds all Armstrong numbers using nested loops.

Input:
Enter starting number: 1
Enter ending number: 500

Output:
Armstrong Numbers are:
1
153
370
371
407
'''
x=int(input("enter starting number: "))
y=int(input("enter ending number: "))
n=x
for i in range(x,y+1):
    n=i
    sum1=0
    power=len(str(i))
    while i>0:
       rem=i%10
       sum1+=rem**power
       i=i//10
    if sum1==n:
       print(sum1)