'''5.
====================================================================
 Student Classroom Matrix Analysis
====================================================================
Scenario
A school stores student marks in a matrix.
Rows represent different classrooms.
Columns represent students in each classroom.
The principal wants to analyze the performance of each classroom by
calculating the total marks scored by students in every row.

Requirements

* Read number of rows from user
* Read number of columns from user
* Read all matrix elements from user
* Display the complete matrix
* Find Row Wise Sum
* Display sum of each row separately

Test Case 1

Input:

Rows = 3
Columns = 3

Matrix:

10 20 30
40 50 60
70 80 90

Output:

Matrix:

10 20 30
40 50 60
70 80 90

Row 1 Sum = 60
Row 2 Sum = 150
Row 3 Sum = 240

------------------------------------------------------------

Test Case 2

Input:

Rows = 2
Columns = 4

Matrix:

1 2 3 4
5 6 7 8

Output:

Matrix:

1 2 3 4
5 6 7 8

Row 1 Sum = 10
Row 2 Sum = 26

------------------------------------------------------------

Test Case 3

Input:

Rows = 2
Columns = 2

Matrix:

100 200
300 400

Output:

Matrix:

100 200
300 400

Row 1 Sum = 300
Row 2 Sum = 700

------------------------------------------------------------

Additional Challenge

Also Display:

* Row Wise Sum
* Row Wise Average
* Row Having Maximum Sum
* Grand Total of Matrix

Sample Output

===== MATRIX REPORT =====

Matrix:

10 20 30
40 50 60
70 80 90

Row 1 Sum = 60
Row 2 Sum = 150
Row 3 Sum = 240

Row 1 Average = 20.0
Row 2 Average = 50.0
Row 3 Average = 80.0

Maximum Sum Row = Row 3
Grand Total = 450

===================================================================='''


r = int(input("Enter the number of rows: "))
c = int(input("Enter the number of columns: "))

matrix = []

for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    matrix.append(row)

print("\n===== MATRIX REPORT =====")

print("\nMatrix:")
for i in matrix:
    for j in i:
        print(j, end=" ")
    print()

max_sum = 0
max_row = 0
grand_total = 0

print("\nRow Wise Sum:")
for i in range(r):
    row_sum = 0
    for j in range(c):
        row_sum += matrix[i][j]

    print("Row", i + 1, "Sum =", row_sum)

    if i == 0 or row_sum > max_sum:
        max_sum = row_sum
        max_row = i + 1

    grand_total += row_sum

print("\nRow Wise Average:")
for i in range(r):
    row_sum = 0
    for j in range(c):
        row_sum += matrix[i][j]

    avg = row_sum / c
    print("Row", i + 1, "Average =", avg)

print("\nMaximum Sum Row = Row", max_row)
print("Grand Total =", grand_total)
