'''
# 4. Cloud Storage Duplicate File Name Resolver

A cloud storage company stores uploaded filenames from users.

Sometimes multiple duplicate filenames are uploaded.

The system should:

* Keep the first occurrence unchanged
* Add (1), (2), (3)... for duplicates

### Input:

```text
file file image file image data
```

### Output:

```text
file file(1) image file(2) image(1) data
```'''
s=input("enter string")
words=s.split()
prev=''
result=''
#count=0
for i in range(len(words)):
      
      count=0
      if words[i] == prev:
          count+=1
          result=result+words[i] +  "(" + str(count) + ") "
          prev=words[i]
      else:
          result+=words[i]
          count+=1
          prev=words[i]
print(result)