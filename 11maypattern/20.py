'''
20) Continuous Diamond Numbers
           1
          2 3
         4 5 6
        7 8 9 10
         4 5 6
          2 3
           1

'''

n=int(input("enter N"))

for i in range(1,n+1):
   print()
   k=i
   for space in range(1,n):
       print(" ",end="")
    
   for j in range(i,i+1):
      print(k,end="")
      k+=1