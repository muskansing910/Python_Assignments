#perfect number
n=int(input("enter the number"))
sum=0
i=1
while i<n:
    if i%n==0:
       sum=sum+i
    i+=1
if  n==sum:
    print("perfect number")

else:

    print("not perfect number")
       