
'''
6) Number Triangle with Dashes
    - - - - 1
    - - - 2 3
    - - 3 4 5
    - 4 5 6 7
    5 6 7 8 9'''
  
n=int(input("enter n :"))
k=1
for i in range(1,n+1):
    print()
    space=1
    while space<=n-i:
        print("_",end="")
        space+=1
    j=1
    k=i
    while j<=i:
        print(k,end="")
        j=j+1
        k=k+1