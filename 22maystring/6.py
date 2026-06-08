'''
# 6. AI Chat Toxic Pattern Detector

An AI moderation system wants to detect whether a sentence contains three consecutive repeating characters.

If found:

```text
Spam Pattern Found
```

Else:

```text
Clean Message
```

### Input:

```text
heyyy broooo welcome
```

### Output:

```text
Spam Pattern Found'''

s=input("enter the string")
unique=''
f=0
words=s.split()
for i in range(len(words)): 
    word=words[i]
    unique=''
    for j in range(len(word)):
        if word[j] in unique:
           print("Spam Pattern Found")
           f=1
           break
        else:
           unique+=word[j]
if f==0:
   print("clean message")
