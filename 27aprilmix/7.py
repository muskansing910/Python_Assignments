'''7. Duck Number Checker

A verification system is used by an e-commerce company to validate promotional coupon numbers. Coupon numbers containing at least one zero in between digits are considered special duck numbers. However, if the number starts with zero, it is rejected immediately.

A duck number is a number that contains at least one zero but does not start with zero.

Example:
1023

Write a program using loops to check whether the entered number is a Duck number.

Input:
1023

Output:
Duck Number
'''

n=int(input("enter the numberr"))
m=n
while n>9:
     rem=n%10
     n=n//10
    


if n==0:
   print("given number is not duck number")
else:
        
      while m>0:
           rem=m%10
           if rem==0:
              print("duck number")
              pass
           m=m//10


    