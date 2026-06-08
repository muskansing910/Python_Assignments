'''
1.
Find the Longest Substring Without Repeating Characters
Cybersecurity Session Tracking System

A cybersecurity company monitors user session IDs generated during secure login sessions.

To detect suspicious repeated patterns, the company wants a Python program that finds the longest substring containing no repeated characters.

Input:
abcabcbb
Output:
abc
'''
s=input("enter string")
longest=""
for i in range(len(s)):
    temp=""
   
    for j in range(i,len(s)):
         if s[j] not in temp:
             temp+=s[j]
         else:
             break
         j+=1
    if len(temp)>len(longest):
        longest=temp
    i+=1
print("longest substring",longest)