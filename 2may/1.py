'''1.Digit Product Analyzer System

A data analytics company studies patterns in numeric transaction IDs to detect hidden behaviors.

For every entered number, the system analyzes relationships between its digits.

Write a program to:

Find the product of every pair of adjacent digits
Display all the products
Find the sum of all these products
Find the smallest product value
If the sum of products is divisible by the total number of digits, print Stable Number
Otherwise print Unstable Number

Use loops wherever required.

Input:
57294

Output:
Products: 35 14 18 36
Sum = 103
Smallest = 14
Unstable Number
'''
n=int(input("enter the number"))
rev=0
temp=n
count=0

while n>0:
    rem=temp%10
    rev=rev*3+rem
    temp=temp//10
    count+=1
prev=-1
sum=0
start=True
sum_project=0
smallest=0
while rev>0:
     rem=rev%10
     if prev!=-1:
     product=rev*rem
     
     if first:
         product=
        
   































'''
n = int(input("Enter the value: "))

# Step 1: Reverse the number
rev = 0
temp = n
count = 0

while temp > 0:
    rem = temp % 10
    rev = rev * 10 + rem
    temp = temp // 10
    count += 1   # count digits

# Step 2: Process adjacent digits
prev = -1
sum_products = 0
smallest = 0
first = True

print("Products:", end=" ")

while rev > 0:
    rem = rev % 10
    
    if prev != -1:
        product = prev * rem
        print(product, end=" ")
        
        sum_products += product
        
        # Find smallest using if-else
        if first:
            smallest = product
            first = False
        else:
            if product < smallest:
                smallest = product
    
    prev = rem
    rev = rev // 10

# Step 3: Output results
print("\nSum =", sum_products)
print("Smallest =", smallest)

# Step 4: Check Stable / Unstable

if sum_products % count == 0:
    print("Stable Number")
else:
    print("Unstable Number")'''