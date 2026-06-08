'''5.
Advanced Password Security Checker

A cyber security company wants to verify whether employee passwords are highly secure before giving system access.

Conditions: Password must:

Start with an uppercase letter
End with a digit
Contain at least 2 digits
Contain at least 1 special character (@ # $ % & *)
Must not contain spaces
Length should be between 8 and 15 characters

Input: Enter password: Python@45

Output: Secure Password'''

pwd = input("Enter Password : ")

i = 0
count = 0
special = 0
space = 0

# length check
length = 0
if 8 <= len(pwd) <= 15:
    length = 1

start_upper = 0
if pwd[0] >= 'A' and pwd[0] <= 'Z':
    start_upper = 1

end_digit = 0
if pwd[-1] >= '0' and pwd[-1] <= '9':
    end_digit = 1

while i < len(pwd):

    ch = pwd[i]


    if ch >= '0' and ch <= '9':
        count += 1


    elif ch in '@#$%&*':
        special = 1


    elif ch == ' ':
        space = 1

    i += 1

if (start_upper == 1 and
    end_digit == 1 and
    count >= 2 and
    special == 1 and
    space == 0 and
    length == 1):

    print("Secure Password")

else:
    print("Not Secure Password")