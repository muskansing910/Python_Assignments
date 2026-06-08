r=int(input("enter the number of rows"))
c=int(input("enter the number of col"))
matrix=[]
for i in range(r):
    rows=[]
    for j in range(c):
        rows.append(int(input()))
    matrix.append(rows)
sum=0
for i in matrix:
  
    for j in range(i,-1,-1):

        print(j,end=" ")
      
    print()
print(sum)