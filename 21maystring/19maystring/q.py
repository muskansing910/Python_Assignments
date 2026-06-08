str=input("enter your string")
result=""
s=str.split()
words=len(s)-1
prev=""
while words>=0:
             if words not in prev:
                result=result+words
                prev=words
             else:
                contiue
             words-=1
