'''6.
Railway Ticket PNR Analyzer

A railway department wants to verify whether a PNR number is valid.

Conditions:
- PNR must start with "PNR"
- Total length should be 12 characters
- Remaining characters should be digits

Input:
Enter PNR: PNR123456789

Output:
Valid PNR Number'''

num=input("Enter the number")
pnr=0
if num[0:3]=='PNR':
    pnr=1
  

i=3
digit=0
while i<len(num):
      ch=num[i]
      if ch>='0' and ch<='9':
          digit=1
      i+=1
if len(num)==12 and digit==1 and pnr==1:
   print("valid PNR number")
else:
   print("invalid PNR number")
