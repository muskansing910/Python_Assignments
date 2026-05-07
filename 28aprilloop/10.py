'''10.Zero Count Prime Scanner

A banking system checks account numbers.

Write a program to:

- Count zero digits
- Find sum of digits
- Add zero count and sum
- Multiply by smallest digit
- Check whether final result is Prime or Not

Input:
908406

Output:
Zero Count = 2
Sum = 27
Smallest Digit = 0
Final Result = 0
Not Prime'''

n=int(input("enter the number"))
count=0
m=n
while n>0:
   rem=n%10
   if rem==0:
      count+=1
   n=n//10
print("Zero count = ",count)
sum=0
x=m
while m>0:
    rem=m%10
    sum=sum+rem
    m=m//10
print("sum = ",sum)
smallest=9
y=x
while x>0:
   rem=x%10
   if rem<smallest:
      smallest=rem
   x=x//10
print("smallest = ",smallest)

final=x*smallest
print("final Result = ",final)
 
i=2
flag=0
while i<=x//2:
     if x%i==0:
        flag=1
        break
     x=x//10
if flag ==0:
   print("Prime")
else: 
   print("non prime")

