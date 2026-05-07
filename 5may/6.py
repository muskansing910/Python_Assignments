'''
6.
Data Validation System – Character Identifier
A system needs to validate user input characters.
If the input is:
Alphabet → display "Alphabet"
Digit → display "Digit"
Otherwise → display "Special Character"
Write a program using inline if to classify the character.
'''

user_input=input("enter the number")
'''
#alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
#digit=[1,2,3,4,5,6,7,8,9,0]
char= "alphabet" if user_input.isalpha() else "digit " if user_input.isdigit() else "special character"
print(char) '''

char = "alph" if user_input in "abcdefghijklmnopqrstuvwxyz" else "digit" if user_input in "1234567890" else "special character"
print(char)