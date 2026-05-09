'''1WAP to find out the sum of all integer between 100 and 200 which are divisible by 9'''
n=int(input("enter the first number"))
m=int(input("enter the second number"))
i=n
sum=0
while i<=m:
    if i%9==0:
       sum=sum+i
    i+=1
print("sum= ",sum)

