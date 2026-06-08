
'''# 7. Enterprise Password Pattern Strength Analyzer
A cybersecurity company wants to validate advanced passwords
## Conditions:
* Minimum 10 characters
* At least:
  * 1 uppercase letter
  * 1 lowercase letter
  * 1 digit
  * 1 special character
* No consecutive repeating characters
* No spaces allowed
### Input:
```text
Pyth@n1234
```
### Output:
```text
Strong Password
```
### Input:

```text
Paaass@12
```
### Output:

```text
Weak Password
```'''
s=input("string:")
char=0
digit=0
space=0
prev=''
special=0
upper=0
if len(s)<=10:
    for i in s:
        if 'a'<= i <='z' :
            if i !=prev:
                char=1
                prev=i
            else:
                char=0 
                prev=i             
        elif 'A'<= i <='Z':
            if i !=prev:
              upper =1  
              prev=i 
            else:
              upper=0
              prev=i
        elif '0'<= i <= '9':
            digit=1
        elif i==" ":
           space=1
        else:
           special=1
if char==1 and space==0 and digit==1 and special==1 and upper==1:
     print("strong ppassword")
else:
   print("weak password")
        
         
            
   
