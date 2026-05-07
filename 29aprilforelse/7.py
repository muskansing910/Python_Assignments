'''
7.
 Alternate Digit Prime Checker
A math lab adds alternate digits from right side.
Write a program to:

- Find sum of alternate digits
- Check whether sum is Prime or Not
Input:
12345
Output:
Alternate Sum = 9
Not Prime

n=int(input("enter the number"))
rev=0
while n>0:
    rem=n%10
    rev=rev*10+rem
    n=n//10
print("Reversed Number",rev)

for i in str(rev):
    rev=int(rev)
    if int(i)%2==0:
        continue
    else:
        sum=sum+int(i)
print("alternate sum = ",sum)
'''
n = int(input("Enter the number: "))
sum = 0
position = 0

while n > 0:
    rem = n % 10

    if position % 2 == 0:
        sum += rem

    position += 1
    n = n // 10

print("Alternate Sum =", sum)

if sum <= 1:
    print("Not Prime")
else:
    for i in range(2, sum):
        if sum % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
