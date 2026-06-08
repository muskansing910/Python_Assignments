'''
4.

Find All Characters with Maximum Frequency
Website Traffic Analysis System

A web analytics company tracks user activity symbols in server logs.

The company wants to identify all characters having the maximum frequency in the given string.

Input:
aabbbccddd
Output:
b d
'''
s=input("enter the string")
result=''
prev=''
rep=''
count=0
for i in s:
    if i==prev:
        for j in prev:
            count+=1
            rep+=i
       
    else:
       prev+=i

print(count)
    