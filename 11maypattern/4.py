'''
4) Vertical Diamond
       *
      * *
     *   *
    *     *
     *   *
      * *
       *
n=int(input("enterr the number"))
for row in range(n+1):
    print()
    for col in range(n+1):
       if row +col==n-3 or col - row==n-3 or row -col==n-3 or  row + col==n+3 :
          print("*",end=" ")
          

       else:
         print(end=" ")
'''
for row in range(7):
    print()
    for col in range(7):
       if row +col==3 or col - row==3 or row -col==3 or  row + col==9:
          print("*",end=" ")
          

       else:
         print(end=" ")     

