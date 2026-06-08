'''
5.
Palindrome Product Code Checker

A factory wants to identify whether a product code reads the same forward and backward.

Input:
Enter product code: MADAM

Output:
Palindrome Code

Input:
Enter product code: PRODUCT

Output:
Not a Palindrome Code
'''
code=input("enter  Product code")
forword=""
backword=""
for i in range(len(code)):
     forword= forword+code[i]
print(forword)
for j in range(len(code)-1,-1,-1):
      backword=backword+code[j]
print(backword)

if forword==backword:
     print("palindorme code")
else:
     print("Not a palindrome code")
