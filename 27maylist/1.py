'''1.Student Marks Management
Create a program to store student marks in a List and perform operations.

Requirements:

Add student marks into a List
Display all marks
Find highest and lowest marks
Count students who scored above 75

Test Cases:

Input: [45, 67, 89, 90, 76] → Highest = 90, Lowest = 45, Count Above 75 = 3
Input: [10, 20, 30] → Highest = 30, Lowest = 10, Count Above 75 = 0
Input: [100, 99, 98] → Highest = 100, Lowest = 98, Count Above 75 = 3'''

n=int(input("enter the no. of subject"))
marks=[]
for i in range(n):
    x=int(input("enter the marks"))
    marks.append(x)
print(marks)
max=marks[0]
for i in marks:
    if i>max:
       max=i
print("highest marks: ",max)

min=marks[0]
for i in marks:
   if  min>i:
       min=i
print("lowest  marks=",min) 
count=0 
for i in marks:
   if i >75:
      count+=1
print("Count Above 75=",count)
   

     
      