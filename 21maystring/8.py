'''
8.
AI Chat Moderation System

A social media company is developing an AI-based chat moderation system that analyzes user messages in real time.

During analysis, the system must identify special symmetric words (palindromes) because they are used as secret tags in internal testing.

A palindrome word is a word that reads the same forward and backward.

Write a Python program to find the first palindrome word present in the sentence.

If no palindrome word exists, print:

No palindrome word found
Input:
madam and arun went to level racecar station
Output:
madam

s=input("enter string")
words=s.split()
result=""
for i in range(len(words)):
    word=words[i]
    rev=""
    for j in range(len(word)-1,-1,-1) :
        rev+=word[j]

    if rev==words[i]:
       result+=words[i]+" "
       f=1
if f==1:
   print(result," are palindrome")
else:
   print("no palindrome found ")
---------------------------------------------'''

s=input("enter string")
words=s.split()
result=""
for i in range(len(words)):
    word=words[i]
    rev=""
    for j in range(len(word)-1,-1,-1) :
        rev+=word[j]

    if rev==words[i]:
       f=1
       break
if f==1:
   print(rev," ")
else:
   print("no palindrome found ")
     
 