"3.WAP to find out all the leap years between two entered years"
n=int(input("enter the first number"))
m=int(input("enter the second number"))
i=n
while i<=m:
    if  i%400==0 or (i%4==0 and i%100!=0):
         print(i)
    i+=1
