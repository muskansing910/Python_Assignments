'''8.
=========================================
ALLOWED CHARACTER VALIDATOR
=========================================

Allowed characters are:
A-Z, a-z, 0-9

Store allowed characters in a Frozen Set.

Menu:
1. Enter Username
2. Validate Username
3. Display Allowed Characters
4. Exit

Requirements:
- Use Frozen Set.
- Username should contain only allowed characters.'''

allowed = frozenset(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
)

username = ""

while True:
    print("""
1. Enter Username
2. Validate Username
3. Display Allowed Characters
4. Exit
""")

    ch = int(input("Enter choice: "))

    if ch == 1:
        username = input("Enter Username: ")

    elif ch == 2:
        if set(username).issubset(allowed):
            print("Valid Username")
        else:
            print("Invalid Username")

    elif ch == 3:
        print("Allowed Characters:")
        print(allowed)

    elif ch == 4:
        print("Thank You")
        break

    else:
        print("Invalid Choice")