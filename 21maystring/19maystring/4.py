'''4.  Instant Messaging Word Encryption System

A messaging application wants to temporarily encrypt messages during
transmission. The encryption rule is to reverse every word individually
while keeping the word positions unchanged.

Input: Enter message: java is powerful

Output: Encrypted Message: avaj si lufrewop

s=input("enter string ")

words=s.split()
i=0
while i<=len(words)-1:
    word=words[i]
    rev=""
    w=len(word)-1
    while w>=0:
      rev=rev+word[w]
     
      w-=1
    print(rev,end=" ")    
    i+=1
'''
s=input("enter string")
words=s.split()
for word in words:
    print(word[::-1],end=" ")