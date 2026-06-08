'''17) Hollow Hourglass
    * * * * * *
      *     *
        * *
         *
        * *
      *     *
    * * * * * *'''
n=int(input("enter N="))
for row in range(n,0,-1):
     print()
     for col in range(1,(n*2)):
         if row==n or  col-row==n-1 or row+col==n+1:
             print("*",end="")
         else:
             print(" ",end="")


for row in range(1,n+1):
     print()
     for col in range(1,(n*2)):
         if row==n or  col-row==n-1 or row+col==n+1:
             print("*",end="")
         else:
             print(" ",end="")
