'''3.

MATRIX PERFORMANCE EVALUATION SYSTEM

A company records the monthly performance scores of employees in a matrix format. Each row represents an employee and each column represents a month.

The HR department wants a menu-driven application to analyze employee performance.

Menu
1. Find Employee with Highest Total Score
2. Find Month with Lowest Average Score
3. Display Employee-wise Maximum Score
4. Exit
Requirements
Choice 1 – Find Employee with Highest Total Score
Calculate the sum of each row.
Display the employee number having the highest total score.
Choice 2 – Find Month with Lowest Average Score
Calculate the average of each column.
Display the month having the lowest average score.
Choice 3 – Display Employee-wise Maximum Score
Find and display the maximum value present in each row.
Sample Input
10 20 30
40 50 60
25 35 45
Output
Employee 2 has Highest Total Score = 150

Month 1 Average = 25
Month 2 Average = 35
Month 3 Average = 45

Employee 1 Max Score = 30
Employee 2 Max Score = 60
Employee 3 Max Score = 45
'''

r = int(input("Enter number of employees (rows): "))
c = int(input("Enter number of months (cols): "))

matrix = []

for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    matrix.append(row)

while True:

    print("\nMENU")
    print("1. Find Employee with Highest Total Score")
    print("2. Find Month with Lowest Average Score")
    print("3. Display Employee-wise Maximum Score")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    match ch:

        case 1:
            max_sum = 0
            emp_no = 0

            for i in range(r):
                total = 0

                for j in range(c):
                    total += matrix[i][j]

                if total > max_sum:
                    max_sum = total
                    emp_no = i + 1

            print("Employee", emp_no,
                  "has Highest Total Score =", max_sum)

        case 2:
            min_avg = None
            month_no = 0

            for j in range(c):

                total = 0

                for i in range(r):
                    total += matrix[i][j]

                avg = total / r

                print("Month", j + 1, "Average =", avg)

                if min_avg is None or avg < min_avg:
                    min_avg = avg
                    month_no = j + 1

            print("Month", month_no,
                  "has Lowest Average Score =", min_avg)

        case 3:
            for i in range(r):

                mx = matrix[i][0]

                for j in range(c):
                    if matrix[i][j] > mx:
                        mx = matrix[i][j]

                print("Employee", i + 1,
                      "Max Score =", mx)

        case 4:
            print("Exiting...")
            break

        case _:
            print("Invalid Choice")
    