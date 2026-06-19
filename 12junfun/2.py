'''2.

ASSIGNMENT: ONLINE COURSE ENROLLMENT & STUDENT MANAGEMENT SYSTEM

A training institute offers multiple courses such as Python, Java, Full Stack Development, Data Science, and React.

Currently, student enrollment details are maintained manually in Excel sheets. As the number of students is increasing, the institute wants to develop a Student Management System using Python.

The system should store student records in a nested dictionary where:

Key → Student ID
Value → Dictionary containing student information

Each student record should contain:

Student Name
Course Name
Mobile Number
Fees
City
Sample Data Structure
{
101:{
    "name":"Ajay",
    "course":"Python",
    "mobile":"9876543210",
    "fees":25000,
    "city":"Indore"
},
102:{
    "name":"Ravi",
    "course":"Java",
    "mobile":"9876500000",
    "fees":22000,
    "city":"Bhopal"
}
}
Menu Driven Program

Display the following menu repeatedly until the user chooses Exit.

=========================================
 STUDENT MANAGEMENT SYSTEM
=========================================

1. Add New Student
2. Search Student
3. Update Course
4. Delete Student
5. Display All Students
6. Count Total Students
7. Display Students By Course
8. Display Students By City
9. Find Student Paying Highest Fees
10. Find Student Paying Lowest Fees
11. Exit
Functional Requirements
1. Add New Student

Accept the following details:

Student ID
Student Name
Course Name
Mobile Number
Fees
City

Store the information in the nested dictionary.

Validation

If Student ID already exists:

Student ID Already Exists
2. Search Student

Accept Student ID from the user.

If found, display complete student information.

Sample Output
Student ID : 101
Name       : Ajay
Course     : Python
Mobile     : 9876543210
Fees       : 25000
City       : Indore

If not found:

Student Not Found
3. Update Course

Accept Student ID.

If found:

Ask for new course name.
Update the course.
Sample Output
Course Updated Successfully
4. Delete Student

Accept Student ID.

If found:

Delete the record.
Sample Output
Student Deleted Successfully

Otherwise:

Student Not Found
5. Display All Students

Display all student records in a proper format.

Sample Output
-----------------------------------
Student ID : 101
Name       : Ajay
Course     : Python
Fees       : 25000
-----------------------------------

Student ID : 102
Name       : Ravi
Course     : Java
Fees       : 22000
-----------------------------------
6. Count Total Students

Display total number of students enrolled.

Sample Output
Total Students : 45
7. Display Students By Course

Accept a course name from the user.

Display all students enrolled in that course.

Sample Output
Enter Course : Python

101  Ajay
105  Neha
112  Aman

If no students are found:

No Students Found
8. Display Students By City

Accept city name from the user.

Display all students belonging to that city.

Sample Output
Enter City : Indore

101  Ajay
108  Ravi
115  Pooja
9. Find Student Paying Highest Fees

Display complete details of the student who has paid the highest fees.

Sample Output
Highest Fee Paying Student

Student ID : 121
Name       : Neha
Course     : Data Science
Fees       : 50000
10. Find Student Paying Lowest Fees

Display complete details of the student who has paid the lowest fees.

Sample Output
Lowest Fee Paying Student

Student ID : 131
Name       : Aman
Course     : React
Fees       : 15000
11. Exit

Terminate the application.

Sample Output
Thank You For Using Student Management System

--'''
students={}

while True:
    print("""=========================================
 STUDENT MANAGEMENT SYSTEM
=========================================

1. Add New Student
2. Search Student
3. Update Course
4. Delete Student
5. Display All Students
6. Count Total Students
7. Display Students By Course
8. Display Students By City
9. Find Student Paying Highest Fees
10. Find Student Paying Lowest Fees
11. Exit """)
    choice = int(input("enter your choice"))
    
    if  choice == 1:
        n = int(input("enter the sizze of dictionary"))
        for i in range(n):
            id=input("enter student id : ")
     
            name=input("enter name: ")
            course=input("enter course: ")
            fees=input("enter fees: ")


            students[id] ={
                "name":name,
                "course":course,
                "fees":fees
             }

        print("students added succesfully")
     

    elif choice == 2:
        search=input("enter the student id to search ")
        
        if search in students:
            print("id :",search)
            print("name: ",students[search]["name"])
            print("course :",students[search]["course"])
            print("fees : " ,students[search]["fees"])
            
        else:
           print("student not found")
   
    elif choice == 3:
           s_id=int(input("enter student id "))
           
           if s_id in students:
               Ucourse= input("enter the course")
               students[s_id][course]=Ucourse
           else:
              print("student not found")
    elif choice == 4:
           sid=int(input("enter student id "))
           
           if sid in students:
                  del students[sid]
                  print("record deleted successfully")
           else:
                  print("student not found")
    elif choice == 5:
           if len(students)==0:
               print("no students in dic")
           else:
              for sid,details in students.items():
                  print("student id = ",sid)
                  print("student name = ",details[name])
                  print("student course = ",details[course])
                  print("student fees = ",details[fees])

    elif choice == 6:
            print("total students",len(students))
             
    elif choice == 7:
        course_dis=input("enter the course ")

        for sid,details in students.items():
              if details[course]==course_dis:
                   
                  print("student id = ",sid)
                  print("student name = ",details[name])
                  print("student course = ",details[course])
                  print("student fees = ",details[fees])

    elif choice == 8:
        city_dis=input("enter the city ")
        for sid,details in students.items():
              if details[city]==city_dis:
                   
                  print("student id = ",sid)
                  print("student name = ",details[name])
                  print("student course = ",details[course])
                  print("student fees = ",details[fees])
    elif choice == 9:
         highest_fees= list(students.keys)[0]
         for i in students:
              if students[i][fees] > highest_fees:
                   highest_fees= students[i][fees]
     
         print("student id = ",i)
         print("student name = ",   highest_fees[name])
         print("student course = ",   highest_fees[course])
         print("student fees = ",   highest_fees[fees])
    elif choice ==  10:
        print("thank you")
        break

        