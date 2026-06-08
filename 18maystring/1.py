'''
1.
Email Username Validator

Conditions:
- Username should start with a letter
- Username can contain letters, digits, underscore (_)
- No spaces allowed
- Length should be between 5 and 12 characters
'''

email = input("Enter username: ")

f = 0

if ((email[0] >= 'a' and email[0] <= 'z') or
    (email[0] >= 'A' and email[0] <= 'Z')) and len(email) >= 5 and len(email) <= 12:

    for i in email:

        if (i >= 'a' and i <= 'z') or (i >= 'A' and i <= 'Z'):

            continue

        elif i >= '0' and i <= '9':

            continue

        elif i == "_":

            continue

        else:
            f = 1
            break

    if f == 0:
        print("Valid Username")
    else:
        print("Invalid Username")

else:
    print("Invalid Username")
