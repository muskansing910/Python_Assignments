'''1.
Find Occurrence of a Word in a String

Product Review Analysis System

An e-commerce company wants to analyze customer reviews.

The company wants a Python program to count how many times a particular word appears in a review.

Input Sentence:

```
iphone is good and iphone battery is strong
```

Word:

```
iphone
```

Output:

```
2
```'''
s=input("enter the string")
word=input("enter the word")
count=0
for i in range(len(s)-len(word)):

    for j in range(len(word)):
         if s[i+j]==word[j]:
             count+=1
print(count1)


           
     
    
