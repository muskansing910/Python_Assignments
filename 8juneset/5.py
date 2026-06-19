'''
5.
=========================================
LIBRARY ISBN MANAGER
=========================================

A library stores unique ISBN numbers of books.

Menu:
1. Add ISBN
2. Remove ISBN
3. Search ISBN
4. Display ISBN List
5. Count Books
6. Exit

Requirements:
- Use Set.
- Duplicate ISBNs are not allowed.
'''

ISBN=set()

while True:
     print(""" 
Menu:
1. Add ISBN
2. Remove ISBN
3. Search ISBN
4. Display ISBN List
5. Count Books
6. Exit
 """)
     ch=int(input("enter the choice"))
     
     if ch==1:
        n=int(input("enter the number of ISBN numbers you wanna add"))
        for i in range(n):
           ISBN.add(input())
      
     elif ch==2:
        rem=input("enter the number you wanna remove ")
        if rem in ISBN :
            ISBN.remove(rem)
        else:
          print("ISBN number not found")

     elif ch==3:
       search = input("enter the number you wanna search ")
       if search in ISBN:
           print("number found ")
       else:
           print("number not found")
 
     elif ch==4:
        print("ISBN numbers are :",ISBN)
   
     elif ch==5:
       print("number of books are :",len(ISBN))
 
     elif ch==6:
        print("thank you")
        break
     else:
        print("Invalid choice ")

