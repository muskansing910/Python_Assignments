'''
18) Binary Floyd Triangle
    1
    0 1
    1 0 1
    0 1 0 1

'''
n=int(input("enter the number"))
for i in range(1,n+1):  
    print()
    if i%2!=0:
      j=1
      while j<=i:
          if j%2!=0:
             print("1",end="")
          else:
             print("0",end="")
          j+=1
    else:
      j=0
      while j<=i-1:
          if j%2!=0:
             print("1",end="")
          else:
             print("0",end="")
          j+=1

          