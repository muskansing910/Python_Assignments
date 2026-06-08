'''
4.
Consonant Counter in Student Name Record

A school management system wants to count how many consonants are present in student names.

Input: Enter student name: Ajay Singh Thakur

Output: Total consonants: 11

NOTE:

Ignore case sensitivity (treat A and a same)
Consider only English alphabets for vowel/consonant counting
Vowels: A, E, I, O, U
'''
name = input("Enter Student Name : ").lower()

i = 0
count = 0

while i < len(name):

    ch = name[i]

    if ch not in 'aeiou':
        count += 1
    if ch==" ":
       count-=1

    i += 1

print("Total consonants =", count)