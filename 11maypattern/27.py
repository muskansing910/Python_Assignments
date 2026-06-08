'''27) Continuous Number Pyramid
            1
           2 3
          4 5 6
         7 8 9 10
'''
n=int(input("entr the number"))
k=1
for i in range(1,n+1):
   print()
   for space in range(n,i,-1):
       print(" ",end=" ")
   for j in range(1,i):
       print(k,end=" ") 
       k+=1