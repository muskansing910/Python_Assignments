'''
23) Plus Star Pattern
          *
          *
    *********
          *
          *
'''

n=6
for i in range(n+1):
    print()
    for j in range(2*n-1):
       if i==n//2 or j==n-1:
          print("*",end="")
       else:
          print(" ",end="")