'''29) Diagonal Number Square
    1 - - -
    - 2 - -
    - - 3 -
    - - - 4'''
n=int(input("enter the input"))
for row in range(1,n+1):
    print()
    for col in range(1,n+1):
        if  row==col:
           print(col,end=" ")
        else:
           print("_",end=" ")



