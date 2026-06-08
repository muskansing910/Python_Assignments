'''

6.

A security system logs employee entry IDs during a day.

Only prime-numbered IDs are considered valid VIP entries.

Tasks:

Extract all prime IDs from the list
Find the sum of prime IDs
Find the maximum prime ID
Count how many prime entries exist

Input:
A list of integers (may contain duplicates and non-prime numbers)

Example 1

Input:
[12, 5, 7, 9, 11, 14, 17]

Output:
Prime IDs = [5, 7, 11, 17]
Sum = 40
Max = 17
Count = 4

Example 2

Input:
[4, 6, 8, 10]

Output:
Prime IDs = []
Sum = 0
Max = -1

Count = 0
'''

n=int(input("enter the size of list"))
print("enter all elements one by one ")
arr=[]
for i in range(n):
    arr.append(int(input()))
print(arr)

prime=[]
count=0
for num in arr:
    prime1=True
    for j in range(2,num):
         if num%j==0:
             prime1=False
             break
    if prime1:
          prime.append(num)
          count+=1

print("prime=",prime)
    
sum=0
for i in prime:
   sum+=i
print("sum=",sum)

if len(prime)>1:
  max=prime[0]
  for i in prime:
     if i>max:
        max=i
  print("max=",max)
  print("count=",count)
else:
   print("max= -1")
