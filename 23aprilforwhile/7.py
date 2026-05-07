'''**7. Count Even Digits**
A data analyst is analyzing numeric IDs and needs to determine how many digits in the ID are even.
Write a program to **count the number of even digits in a given number using loops**.

Input: 123456
Output: Even digits count = 3

---
'''
n=int(input("enter any number"))
count=0
while n>0:
  rem=n%10
  if rem%2==0:
     count+=1
  else:
     count=count
  n=n//10
print(count)
        
    