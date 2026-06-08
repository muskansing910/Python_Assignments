#90 Remove adjacent duplicates recursively. S = "azxxzy" "ay"
s=input("enter string")
prev=''
result=''
for i in range(len(s)):
     if s[i]==s[-(i+1)]:
          continue
     else:
        result+=s[i]
print(result)   