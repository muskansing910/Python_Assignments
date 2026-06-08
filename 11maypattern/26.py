'''26) Right Hollow Number Triangle
    1
    12
    1 3
    1  4
    12345
'''
n=5
k=2
for i in range(n+1):
    print()
    for j in range(1,i+1):
        if j==1 or i==n or j==i:
           print(j,end="")
       
        else:
              print(" ",end="")