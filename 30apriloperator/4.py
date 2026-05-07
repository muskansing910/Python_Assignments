'''4.Spy Number Detector

A cybersecurity system flags special numeric codes.

A number is called a Spy Number if:
Sum of digits = Product of digits

Write a program to check whether the entered number is Spy Number or Not.

Input:
1124

Output:
Spy Number
'''
n=int(input("enter the number"))
sum=0
product=1
while n>0:
   rem=n%10
   sum=sum+rem
   product=product*rem
   n=n//10
print("sum = ",sum)
print("product = ",product)
if sum==product:
    print("spy number")
else:
    print("not a spy number")