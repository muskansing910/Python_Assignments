'''22) Inverted Hollow Pyramid
    *********
     *     *
      *   *
       * *
        *
'''
n=int(input("enter N="))
for i in range(n,0,-1):
    print()
    for j in range(0,(n*2)-1):
        if i+j==5 or j-i==3 or i==n:

          print("*",end="")
        else :
             print(" ",end="")
    