'''2) Hollow Rectangle
    *********
    *       *
    *       *
    *       *
    *********'''
n=int(input("enter the number"))
for i in range(1,n+1):
    print()
    

    for j in range(1,n*2):
        if j==1 or j==(n*2)-1 or i==1 or i==n: 
           print("*",end="")
        else:
           print(" ",end="")
     
