'''2.WAP to print Square, Cube and Square Root of all numbers from 1 to N'''
import math
n=int(input("enter the number"))
i=1
while i<=n:
   print("-------------")
   print("number = ",i)
   print("square = ",i**2)
   print("cube= ",i**3)
   print("square root = ", math.sqrt(i))
   i+=1