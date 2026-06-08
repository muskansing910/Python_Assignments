'''
# 2. AI Auto-Correct Consecutive Word Remover

An AI-powered typing assistant often captures duplicate consecutive words while converting speech into text.

The company wants a Python program that removes only consecutive duplicate words while preserving the original sentence structure.

### Input:

```text
hello hello hello team meeting meeting started
```

### Output:

```text
hello team meeting started
```

---
'''
s=input("enter string")
words=s.split()
result=""
prev=""

for i in range(len(words)):
           if words[i] not in prev:
              result+=words[i]+" "
              prev+=words[i]
s=result
print(s)

              
   