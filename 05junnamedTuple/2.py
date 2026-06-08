QUESTION 2: STUDENT RESULT PROCESSING
=====================================

A training institute wants to manage student records using NamedTuple.

Fields:
roll_no, name, course, marks

Requirements:

1. Read N student records from the user and store them in a list of NamedTuples.

---

2. Display all student details.

---

3. Find and display the topper of the class.

---

4. Count and display the number of students scoring above 80 marks.

---

5. Calculate and display the average marks.

---

6. Accept a course name from the user and display all students enrolled in that course.

---

Test Case:

Input:
Enter number of students: 4

1 Ravi Python 85
2 Anjali Java 78
3 Karan Python 92
4 Pooja Testing 88

Enter course: Python

Expected Output:
Topper:
3 Karan Python 92

Students Above 80:
3

Average Marks:
85.75

Students in Python Course:
1 Ravi Python 85
3 Karan Python 92

=====================================================================

'''
=====================================================================
QUESTION 2: STUDENT RESULT PROCESSING
=====================================

A training institute wants to manage student records using NamedTuple.

Fields:
roll_no, name, course, marks

Requirements:

1. Read N student records from the user and store them in a list of NamedTuples.

2. Display all student details.

3. Find and display the topper of the class.

4. Count and display the number of students scoring above 80 marks.

5. Calculate and display the average marks.

6. Accept a course name from the user and display all students enrolled in that course.
=====================================================================
'''

from collections import namedtuple

Student = namedtuple("Student",
                     ["roll_no", "name", "course", "marks"])

n = int(input("Enter number of students: "))

students = []

for i in range(n):
    print("\nEnter details of Student", i + 1)

    roll_no = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    marks = int(input("Enter Marks: "))

    students.append(
        Student(roll_no, name, course, marks)
    )

# Display all student details
print("\nAll Student Details:")
for i in students:
    print(i.roll_no, i.name, i.course, i.marks)

# Find topper
topper = students[0]

for i in students:
    if i.marks > topper.marks:
        topper = i

print("\nTopper:")
print(topper.roll_no, topper.name,
      topper.course, topper.marks)

# Count students above 80
count = 0

for i in students:
    if i.marks > 80:
        count += 1

print("\nStudents Above 80:")
print(count)

# Calculate average marks
total = 0

for i in students:
    total += i.marks

average = total / len(students)

print("\nAverage Marks:")
print(average)

# Course-wise students
course_name = input("\nEnter Course: ")

print("\nStudents in", course_name, "Course:")

found = False

for i in students:
    if i.course.lower() == course_name.lower():
        print(i.roll_no, i.name,
              i.course, i.marks)
        found = True

if found == False:
    print("No students found in this course.")
