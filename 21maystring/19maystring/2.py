'''
2.  Corporate Employee Short ID Generator

A multinational company wants to automatically generate short IDs for
employees while creating official email accounts. The system should take
the employee’s full name and create an ID using the first character of
each word.

Conditions: - Take first character of every word - Convert all
characters to uppercase

Input: Enter employee name: ajay singh thakur

Output: Employee Short ID: AST

name=input("Enter employee name:")
result=""
i=0
while i<len(name):
    if (i==0 and "a"<=name[i]<="z") or  (name[i-1]==" " and 'a'<=name[i]<='z'):
        upper=ord(name[i])-32
        result=result+chr(upper)
    i+=1
print(result)

''''
name=input("enter the name")
result=""
for i in range(len(name)):
   if i==0 and 'a'<=name[i]<='z':
      upper=ord(name[i])-32
      result=result+chr(upper)
   elif name[i-1]==" " and 'a'<=name[i]<='z':
      upper=ord(name[i])-32
      result=result+chr(upper)
   #elif i==0 and 'A'<=name[i]<='Z':
       #result+=name[i]
   #elif name[i-1]==" " and 'A'<=name[i]<='Z':
       #result+=name[i]
   else:

      continue
print(result)