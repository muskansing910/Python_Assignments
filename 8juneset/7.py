'''7.
=========================================
MISSING ALPHABET FINDER
=========================================

Enter a sentence and find which
alphabets are missing.

Menu:
1. Enter Sentence
2. Display Missing Alphabets
3. Count Missing Alphabets
4. Exit

Requirements:
- Use Set containing a-z.'''

sentence = ""

all_alpha = set("abcdefghijklmnopqrstuvwxyz")

while True:
    print("""
1. Enter Sentence
2. Display Missing Alphabets
3. Count Missing Alphabets
4. Exit
""")

    ch = int(input("Enter choice: "))

    if ch == 1:
        sentence = input("Enter a sentence: ")

    elif ch == 2:
        present = set(sentence.lower())
        missing = all_alpha - present
        print("Missing Alphabets:", missing)

    elif ch == 3:
        present = set(sentence.lower())
        missing = all_alpha - present
        print("Count of Missing Alphabets:", len(missing))

    elif ch == 4:
        print("Thank You")
        break

    else:
        print("Invalid Choice")