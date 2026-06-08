'''2.Employee Salary Processing
Store employee salaries in a List and calculate details.

Requirements:

Store salaries
Find average salary
Display salaries greater than average
Remove salaries below 15000

Test Cases:

Input: [10000, 20000, 30000] → Average = 20000, Above Average = 30000
Input: [15000, 15000, 15000] → Average = 15000
Input: [5000, 7000] → Remaining List = []

'''
n=int(input("enter the no. of  employees"))
salary=[]
for i in range(n):
    x=int(input("enter salary of employee"))
    salary.append(x)
print(salary)
sum=0
for i in salary:
    sum+=i
average=sum/n
print("average=",average)

greater_average=[]
for i in salary:
   if i>average:
      greater_average.append(i)
print("salary greater then average : ",greater_average)

salary_below=[]
for i in salary:
   if i>=15000:
       salary_below.append(i)
print("salary above 15000: ",salary_below)
    
       
   

