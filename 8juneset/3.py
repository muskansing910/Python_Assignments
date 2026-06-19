'''
3.
=========================================
WEBSITE VISITOR TRACKING SYSTEM
=========================================

A website stores unique visitor IDs.

Menu:
1. Add Visitor
2. Remove Visitor
3. Check Visitor
4. Display All Visitors
5. Count Unique Visitors
6. Clear Visitor Data
7. Exit

Requirements:
- Use a set to store visitor IDs.
- Duplicate visitor IDs should not be stored.
- Use add(), remove(), and membership operations.'''


visitor = set()

while True:

    print("""
1. Add Visitor
2. Remove Visitor
3. Check Visitor
4. Display All Visitors
5. Count Unique Visitors
6. Clear Visitor Data
7. Exit
""")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter number of visitors to add: "))
        for i in range(n):
            visitor.add(input("Enter Visitor ID: "))

    elif choice == 2:
        rem = input("Enter Visitor ID to remove: ")
        if rem in visitor:
            visitor.remove(rem)
            print("Updated Set:", visitor)
        else:
            print("Visitor ID not found")

    elif choice == 3:
        check = input("Enter Visitor ID to check: ")
        if check in visitor:
            print("Visitor exists")
        else:
            print("Visitor does not exist")

    elif choice == 4:
        print("Visitors:", visitor)

    elif choice == 5:
        print("Total Unique Visitors:", len(visitor))

    elif choice == 6:
        visitor.clear()
        print("All visitor data cleared")

    elif choice == 7:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")