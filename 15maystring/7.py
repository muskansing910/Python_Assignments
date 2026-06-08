'''
7.
Vehicle Number Plate Checker

The traffic department wants to validate vehicle registration numbers.

Conditions:
- First 2 characters should be alphabets
- Next 2 should be digits
- Total length should be 10

Input:
Enter vehicle number: MP04AB1234

Output:
Valid Vehicle Number'''

num=input("Enter vehicle number:").lower()
alph=0
digit=1
if 'z'>=num[0:2]>='a':
     alph=1
if '0'<=num[2:5]<='9':
     digit=1
if len(num)==10 and alph==1 and digit==1:
    print("Valid Vehicle Number")
else:
       print("Invalid Vehicle Number")
