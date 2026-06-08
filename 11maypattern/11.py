'''
11) Butterfly Number Pattern
    1      1
    12    21
    123  321
    12344321
    123  321
    12    21
    1      1
'''
n=int(input("N="))
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        print(j,end="")
    for space in range((n-i)*2):
        print(" ",end="")
    for k in range(i,0,-1):
        print(k,end="")
#----------------------------
for i in range(n-1,0,-1):
    print()
    for j in range(1,i+1):
        print(j,end="")
    for space in range((n-i)*2):
        print(" ",end="")
    for k in range(i,0,-1):
        print(k,end="")

