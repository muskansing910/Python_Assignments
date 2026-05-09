'''
14.Floor Movement System (Elevator)
An elevator system takes the current floor and destination floor as input.

If current floor < destination → move upward and display floors
If current floor > destination → move downward and display floors
If both are same → display "Already on the same floor"

Write a program using if-elif-else and loops to simulate elevator movement.

Input: 1, 5
Output: 1 → 2 → 3 → 4 → 5

Input: 7, 3
Output: 7 → 6 → 5 → 4 → 3
----------------------------------------------------------------------------------------
**11. Count Occurrence of a Digit**
A system logs repeated digits in a number for pattern analysis and reporting.
Write a program to **count how many times a given digit appears in a number using loops**.

Input: Number = 122312, Digit = 2
Output: 3


n=int(input("enter the number"))
digit=int(input("enter the number"))
count=0
o=n
while n>0:
   rem=n%10
   if rem==digit:
     count+=1
   n=n//10
print(count)
------------------------------------------------------------------------------------------

**12. Multiplication of Digits**
A puzzle game calculates a score by multiplying all digits of a number together. After calculating the score, the game also checks whether the final score is even or odd to assign a bonus.
Write a program to **find the product of all digits of a number using loops and then check whether the result is even or odd**.

Input: 1234
Output: 24
Even

n=int(input("enter the number"))
product=1
while n>0:
   rem=n%10
   product=rem*product
   n=n//10
print("product=",product)
if product%2==0:
   print("even")
else:
   print("odd")
-------------------------------------------------------------------------------------------------------------------------

**13. Number Range Display System (if-elif with loops)**
A number analysis tool processes two input values and displays numbers between them based on their relationship.

* If the first number is less than the second, display numbers in ascending order
* If the first number is greater than the second, display numbers in descending order
* If both numbers are equal, display "Both numbers are same"

Write a program using **if-elif-else and loops** to implement this logic.

Input: 5, 10
Output: 5 6 7 8 9 10

Input: 10, 5
Output: 10 9 8 7 6 5

Input: 7, 7
Output: Both numbers are same

n=int(input("enter the first number"))
m=int(input("enter the second number"))

if n<m:
   for i in range(n,m+1):
       print(i,end=" ")
elif m<n:
   for i in range(m,n-1,-1):
       print(i,end=" ")
else:
   print("both are equal")
---------------------------------------------------------------------------------------------------------------------------

14.Floor Movement System (Elevator)
An elevator system takes the current floor and destination floor as input.

If current floor < destination → move upward and display floors
If current floor > destination → move downward and display floors
If both are same → display "Already on the same floor"

Write a program using if-elif-else and loops to simulate elevator movement.

Input: 1, 5
Output: 1 → 2 → 3 → 4 → 5

Input: 7, 3
Output: 7 → 6 → 5 → 4 → 3
#----------------------------------------------------------------------------------------

n=int(input("enter the first number"))
m=int(input("enter the second number"))
---------------------------------------------------------------------------------
'''



