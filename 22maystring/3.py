''' 3. Secure Banking Transaction Analyzer

A banking server generates encrypted transaction IDs using letters and digits.

The fraud detection team wants a Python program to find the first digit that does not repeat in the transaction ID.

If no unique digit exists, print:

```text
No unique digit found
```

### Input:

```text
A122334455667789
```

### Output:

```text
8'''
s=input("enter string")

f=0
for i in range(1,len(s)):
     count=0
     for j in range(1,len(s)):
          if s[i]==s[j]:
             count+=1
          
     if count==1:
        print("first non repeated character",s[i])
        f=1
        break     
if f==0:
   print("no non repeat digit found")
 
                
        
             