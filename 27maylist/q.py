n=int(input("enter size"))
arr=[]
print("enter element one by one")
for i in range(n):
   arr.append(int(input()))

print(arr) 
last=arr[n-1]
for i in range(n-1,-1,-1):
    arr[i]=arr[i-1]

arr[0]=last

print(arr)