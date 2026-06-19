"""4.
=========================================
FROZEN SET SUBJECT MANAGEMENT
=========================================

An institute offers fixed subjects:

Python
Java
MySQL
React
Spring Boot

These subjects cannot be modified after creation.

Menu:
1. Display Subjects
2. Search Subject
3. Count Subjects
4. Attempt to Add Subject
5. Exit

Requirements:
- Use Frozen Set.
- Show that modification is not allowed."""

subjects=frozen("python ","java","MySQL","React","Spring Boot")

while True:
     print(""" 
Menu:
1. Display Subjects
2. Search Subject
3. Count Subjects
4. Attempt to Add Subject
5. Exit

""")
     choice=int(input("enter the choice"))

     if choice == 1:
         print("subjects are ",subject)
     
     elif choice == 2:
          search=input("enter a subject to search ")
          if search in subject:
              print("subject found")
          else:
              print("not found")
     elif choice == 3:
         print("count of subject is : ",len(subject))
    
     elif choice == 4:
         newsub=input("enter a new subject to add ")
         subject.add(newsub)
     
     elif choice == 5:
         print("thank you")
         break
  
     else:
         print("invalid choice")
