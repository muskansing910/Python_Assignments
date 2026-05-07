
'''
2. Multi Stage Prime Lock System

A smart locker opens only if final derived number is prime.

Write a program to:

- Find sum of digits
- Find product of digits
- Find difference between product and sum
- Count digits in difference
- Add digit count to difference
- Check whether final result is Prime or Not

Input:
234

Output:
Sum = 9
Product = 24
Difference = 15
Digits = 2
Final Result = 17
Prime
'''
n=int(input("Enter a number:"))
sum=0
product=1
while n>0:
    rem=n%10
    sum=sum+rem
    product=product*rem
    n=n//10
print("Sum = ",sum)
print("Product = ",product)
difference=product-sum
print("Difference = ",difference)
count=0
diff=difference
while(difference>0):
    rem=difference%10
    count+=1
    difference=difference//10
print("digits = ",count)
final=count+diff
print("Final Result = ",final)

for i in range(2,final):
    if final%i==0:
        print("Not Prime")
        break
else:
    print("Prime")
