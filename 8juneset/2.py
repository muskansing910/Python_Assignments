'''
2.
=========================================
ONLINE COURSE ENROLLMENT SYSTEM
=========================================

An institute offers:
1. Python Course
2. Java Course

Store enrolled student email IDs using sets.

Menu:
1. Enroll Student in Python
2. Enroll Student in Java
3. Display Python Students
4. Display Java Students
5. Find Students Enrolled in Both Courses
6. Find Students Enrolled Only in Python
7. Find Students Enrolled Only in Java
8. Check Enrollment in Python Course
9. Display Total Unique Students
10. Exit

Requirements:
- Use two sets.
- Use membership operator (in).
- Use union, intersection and difference operations.
'''

java = set()
python = set()


while True:
	print("""Menu:
1. Enroll Student in Python
2. Enroll Student in Java
3. Display Python Students
4. Display Java Students
5. Find Students Enrolled in Both Courses
6. Find Students Enrolled Only in Python
7. Find Students Enrolled Only in Java
8. Check Enrollment in Python Course
9. Display Total Unique Students
10. Exit
""")
	choice=int(input("enter your choice"))
        if choice == 1:
             n1 = int(input("Enter number of students in Coding Club: "))
             for i in range(n1):
                 python.add(input("Enter Student email ID: "))

        elif choice == 2:
              n2 = int(input("Enter number of students in Robotics Club: "))
              for i in range(n2):
                 java.add(input("Enter Student email ID: "))

    elif choice == 3:
        print("Coding Club Students:", python)

    elif choice == 4:
        print("Robotics Club Students:", java)

    elif choice == 5:
        print("Students in Both Clubs:", python & java)

    elif choice == 6:
        print("Students Only in python:", python - java)

    elif choice == 7:
        print("Students Only in java", java - python)

    elif choice == 8:
        print("check enrollments in python :", python)

    elif choice == 9:
        print("display total unnique students:", len(coding | robot))

    elif choice == 10:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

