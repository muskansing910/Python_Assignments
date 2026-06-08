#Wap to find the no. of unique character in a string
s=input("enter string")
i=0
f=0
res=0
while i<len(s):
     c1=0
     j=0
     while j<len(s):
          if s[i]==s[j]:
             c1+=1
          j+=1
     if c1==1:
        c2+=1
        res+=s[i]
        f=1
     i+=1
     print(res,end=" ")
     count
if f==0:
   print("No non repeated character found")

     
         
          
          