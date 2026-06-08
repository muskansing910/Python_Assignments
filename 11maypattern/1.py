'''1) Hollow Pyramid
        *
       * *
      *   *
     *     *
    *********

for row in range(1,5):
    print()

    for col in range(1,8):
       if  row==4 or row+col==5 or col-row==3:
          print("*",end="")
       else:
          print(" ",end="")


'''
n= int(input("enter the number"))

for row in range(1, n + 1):
    print()
    for col in range(1,2*n):
       if row==n or row+col==n+1 or col-row ==n-1   :
          print("*",end="")
       else:
        print(" ", end="")



    

   

