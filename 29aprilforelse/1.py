'''1. Triple Operation Prime Verification System

A cybersecurity company generates a security score from entered access code.

Write a program to:

- Find sum of digits of the number
- Reverse the number
- Find absolute difference between original number and reverse
- Add digit sum and difference
- Check whether final result is Prime or Not Prime

Input:
4215

Output:
Sum of Digits = 12
Reverse = 5124
Difference = 909
Final Result = 921
Not Prime

'''

n=int(input('Enter a number: '))
sum=0
reverse=0
original=n
while n>0:
    rem=n%10
    reverse=reverse*10+rem
    sum=sum+rem
    n=n//10
print("Sum of Digits = ",sum)
print("Reverse = ",reverse)
difference=abs(original-reverse)
print("Difference = ",difference)
add=sum+difference
print("final result = ",add)

if original<=1:
    print("not Prime")
else:
    for i in range(2,original):
        if original%i==0:
            print("not Prime")
            break
    else:
        print("Prime")