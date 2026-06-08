'''
8.
Find the Second Highest Repeating Character in a String

Social Media Trend Analysis System

A social media company analyzes hashtags and user comments to identify trending character patterns.

The analytics team wants a Python program to find the character with the second highest frequency in a given string.

This helps detect secondary trending patterns in user activity.

Input:

aaabbbbccddeee

Output:

e

Explanation:

b occurs 4 times → highest
e occurs 3 times → second highest

Condition:

Program should work for both uppercase and lowercase letters.
Spaces should be ignored.
If no second highest frequency exists, print:
Second highest repeating character not found
'''
s=input("enter a string")

max1=0
max2=0

char1=""
char2=""

checked=""

i=0
while i<len(s):
    count=0
    if s[i]!=" " and s[i] not in checked:
        checked+=s[i]
        j=0
        while j < len(s):
            if s[i] == s[j]:
                count += 1

            j += 1
        if count > max1:

            max2 = max1
            char2 = char1

            max1 = count
            char1 = s[i]

        elif count > max2 and count != max1:
 
            max2 = count
            char2 = s[i]

    i += 1

if char2 != "":
    print(char2)

else:
    print("Second highest repeating character not found")    
     
        
   