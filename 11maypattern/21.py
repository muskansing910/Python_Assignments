'''21) Hollow Pyramid (Practice)
            *
           * *
          *   *
         *     *
        *********
'''
n=int(input("enter N="))
for i in range(1,n+1):
    print()
    for j in range(1,2*n-1):
       if i+j==n or j-i==n-2 or i==n:
          print("*",end="") 
       else:
          print(" ",end="")