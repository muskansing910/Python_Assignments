'''9) Hollow Diamond Square
    ***********
    ****   ****
    ***     ***
    **       **
    *         *
    *         *
    **       **
    ***     ***
    ****   ****
    ***********'''
n=int(input("enter N="))
for i in range(n,-1,-1):
    print()
    j=i
    while j>=1:
        print("*",end="")
        j=j-1
    for space in range((n-i)*2):
        print(" ",end="")
    k=i
    while k>=1:
        print("*",end="")
        k=k-1  
    #-----------------------
for i in range(1,n+1):
    print()
    j=1
    while j<=i:
        print("*",end="")
        j=j+1
    for space in range((n-i-1)*2):
        print(" ",end="")
    k=1
    while k<=i:
        print("*",end="")
        k=k+1  

           