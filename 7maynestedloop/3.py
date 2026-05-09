'''
3.
Prime Number Range Checker

A cyber security system generates prime numbers for encryption analysis.
The user enters a starting number and ending number.
The system checks and displays all prime numbers between the given range using nested loops.

Input:
Enter starting number: 10
Enter ending number: 50

Output:
Prime Numbers are:
11
13
17
19
23
29
31
37
41
43
47
'''
x=int(input("enter starting number: "))
y=int(input("enter ending number: "))
n=x
for i in range(x,y+1):
    j=1
    sum=0
    while j<i:
        if i%j==0:
           sum=sum+i
        j+=1
    if sum==i:
       print(i)
