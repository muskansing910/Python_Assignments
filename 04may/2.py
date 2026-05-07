'''
2. Digit Sum Mirror Checker

A validation system checks symmetry in digit sums.

Write a program to:

Split number into two halves
Find sum of first half digits
Find sum of second half digits
Display both sums
If both sums are equal → print Balanced Number
Else → print Unbalanced Number

Input:
123321

Output:
First Half Sum = 6
Second Half Sum = 6
Balanced Number
'''
n=int(input("enter the number"))

n_s=str(n)
length_n=len(n_s)
halflength=length_n//2

divisor=10**halflength
first_half = n//divisor
second_half = n%divisor

sum_firstHalf=0
while first_half>0:
      rem1=first_half%10
      sum_firstHalf+=rem1
      first_half//= 10
print("sum of first half = ",sum_firstHalf)
sum_secondhalf=0
while second_half>0:
      rem2=second_half%10
      sum_secondhalf+=rem2
      second_half = second_half//10
print("sum of second half = ",sum_secondhalf)

if sum_firstHalf==sum_secondhalf:
    print("balanced number")
else:
    print("unbalanced number")


    

     