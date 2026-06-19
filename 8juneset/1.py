1.
=========================================
STUDENT CLUB MEMBERSHIP SYSTEM
=========================================

1. Add Student to Coding Club
2. Add Student to Robotics Club
3. Display Students in Coding Club
4. Display Students in Robotics Club
5. Find Students in Both Clubs
6. Find Students Only in Coding Club
7. Find Students Only in Robotics Club
8. Display All Unique Club Members
9. Display Total Unique Club Members
10. Exit


coding = set()
robot = set()

while True:
    print("""
=========================================
STUDENT CLUB MEMBERSHIP SYSTEM
=========================================

1. Add Student to Coding Club
2. Add Student to Robotics Club
3. Display Students in Coding Club
4. Display Students in Robotics Club
5. Find Students in Both Clubs
6. Find Students Only in Coding Club
7. Find Students Only in Robotics Club
8. Display All Unique Club Members
9. Display Total Unique Club Members
10. Exit
""")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n1 = int(input("Enter number of students in Coding Club: "))
        for i in range(n1):
            coding.add(input("Enter Student ID: "))

    elif choice == 2:
        n2 = int(input("Enter number of students in Robotics Club: "))
        for i in range(n2):
            robot.add(input("Enter Student ID: "))

    elif choice == 3:
        print("Coding Club Students:", coding)

    elif choice == 4:
        print("Robotics Club Students:", robot)

    elif choice == 5:
        print("Students in Both Clubs:", coding & robot)

    elif choice == 6:
        print("Students Only in Coding Club:", coding - robot)

    elif choice == 7:
        print("Students Only in Robotics Club:", robot - coding)

    elif choice == 8:
        print("All Unique Club Members:", coding | robot)

    elif choice == 9:
        print("Total Unique Club Members:", len(coding | robot))

    elif choice == 10:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")