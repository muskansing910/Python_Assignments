'''=====================================================================
QUESTION 1: EMPLOYEE SALARY ANALYSIS
====================================

A company wants to store employee details and generate salary reports using NamedTuple.
Fields:
emp_id, emp_name, department, salary
Requirements:
1. Read N employee details from the user and store them in a list of NamedTuples.
2. Display all employee details.
3. Find and display the employee with the highest salary.
4. Find and display the employee with the lowest salary.
5. Calculate and display the average salary of all employees.
6. Accept a department name from the user and display all employees belonging to that department.
Test Case:

Input:
Enter number of employees: 4

101 Rahul IT 50000
102 Priya HR 45000
103 Amit IT 70000
104 Neha Finance 60000

Enter department: IT

Expected Output:
Highest Salary Employee:
103 Amit IT 70000

Lowest Salary Employee:
102 Priya HR 45000

Average Salary:
56250.0

Employees in IT Department:
101 Rahul IT 50000
103 Amit IT 70000

====================================================================='''

from collections import namedtuple

Employee = namedtuple("Employee",["id", "name", "department", "salary"])

n = int(input("Enter number of employees: "))

employees = []

for i in range(n):
    print("\nEnter details of Employee", i + 1)

    emp_id = int(input("Enter Employee ID: "))
    emp_name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = int(input("Enter Salary: "))

    employees.append(
        Employee(emp_id, emp_name, department, salary)
    )

# Display all employees
print("\nAll Employee Details:")
for i in employees:
    print(i.id, i.name, i.department, i.salary)

# Highest salary employee
highest = employees[0]

for i in employees:
    if i.salary > highest.salary:
        highest = i

print("\nHighest Salary Employee:")
print(highest.id, highest.name,
      highest.department, highest.salary)

# Lowest salary employee
lowest = employees[0]

for i in employees:
    if i.salary < lowest.salary:
        lowest = i

print("\nLowest Salary Employee:")
print(lowest.id, lowest.name,
      lowest.department, lowest.salary)

# Average salary
total = 0

for i in employees:
    total += i.salary

average = total / len(employees)

print("\nAverage Salary:")
print(average)

# Department-wise employees
dept = input("\nEnter department: ")

print("\nEmployees in", dept, "Department:")

found = False

for i in employees:
    if i.department.lower() == dept.lower():
        print(i.id, i.name,
              i.department, i.salary)
        found = True

if found == False:
    print("No employees found in this department.")