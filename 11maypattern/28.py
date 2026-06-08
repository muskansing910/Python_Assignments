'''28) Hollow Square
    *****
    *   *
    *   *
    *   *
    *****

'''
n=int(input("enter n "))
for row  in range(1,n+1):
      print()
      for col in range(1,n+1):
          if row==1 or row==n or col==n or col==1:
              print("*",end="")
          else :
              print(" ",end="") 
       