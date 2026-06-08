'''
5. Website URL Verification System

A software company is developing an automated website registration
portal. Before saving a website address, the system must verify whether
the URL follows the required company format.

Conditions: - Must start with www - Must end with .com

Input: Enter website: www.amazon.com

Output: Valid Website
'''
web=input("Enter the Website")
if web[0:4]=='www.' and web[-4:]==".com":
          print("valid  website")
else:
    print("Invalid website")

          