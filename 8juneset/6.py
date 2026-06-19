'''
6.

=========================================
COMMON CHARACTER FINDER
=========================================

Enter two strings and find common characters.

Menu:
1. Enter First String
2. Enter Second String
3. Display Common Characters
4. Count Common Characters
5. Exit

Example:
String1: python
String2: typhoon

Output:
{p, t, h, o, n}
'''
s1 = ""
s2 = ""

while True:
    print("""
Menu:
1. Enter First String
2. Enter Second String
3. Display Common Characters
4. Count Common Characters
5. Exit
""")

    ch = int(input("Enter the choice: "))

    if ch == 1:
        s1 = input("Enter the first string: ")

    elif ch == 2:
        s2 = input("Enter the second string: ")

    elif ch == 3:
        common = set(s1) & set(s2)
        print("Common Characters:", common)

    elif ch == 4:
        common = set(s1) & set(s2)
        print("Count of Common Characters:", len(common))

    elif ch == 5:
        print("Thank You")
        break

    else:
        print("Invalid Choice")