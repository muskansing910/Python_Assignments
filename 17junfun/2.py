'''
2.
NUMBER ANALYSIS SYSTEM

Scenario:

A software company wants to develop a Number Analysis System. The application should be menu-driven and perform different mathematical operations on a given number.

MENU

1. Check Perfect Number
2. Check Prime Number
3. Find Reverse of a Number
4. Calculate Factorial
5. Display Factors of a Number
6. Exit

Requirements

Choice 1 – Check Perfect Number

* Accept a number from the user.
* Pass the number to a function.
* The function should return True if the number is Perfect, otherwise False.
* Display an appropriate message based on the returned value.

Choice 2 – Check Prime Number

* Accept a number from the user.
* Pass the number to a function.
* The function should return a message such as "Prime Number" or "Not a Prime Number".
* Display the returned message.

Choice 3 – Find Reverse of a Number

* Accept a number from the user.
* Pass the number to a function.
* The function should return the reversed number.
* Display the returned value.

Choice 4 – Calculate Factorial

* Accept a number from the user.
* Pass the number to a function.
* The function should return the factorial value.
* Display the returned value.

Choice 5 – Display Factors of a Number

* Accept a number from the user.
* Pass the number to a function.
* The function should return all factors of the given number.
* Display the returned factors.

Choice 6 – Exit

Sample Output

Enter Choice : 1

Enter Number : 28

28 is a Perfect Number

---

Enter Choice : 2

Enter Number : 17

Prime Number
---

Enter Choice : 3

Enter Number : 1234

Reverse Number : 4321

---

Enter Choice : 4

Enter Number : 5

Factorial : 120

---

Enter Choice : 5

Enter Number : 12

Factors : 1 2 3 4 6 12

---

Important Instructions

1. Create separate functions for each operation.
2. Use parameters to pass values to functions.
3. Use return statements appropriately.
4. Different functions should return different types of values such as Boolean, String, Integer, and Collection/List.
5. Avoid using global variables.
6. Implement the solution using a menu-driven approach.
7. Write meaningful function names and maintain proper code readability.
'''

def perfect(num):
    temp = num
    f=True
    pro=0
    for i in range(1,num):
       if temp%i==0:
          pro+=i
    if pro == num:
         return True
    else:
        return False

def prime(num):
     temp=num
     f=True
     for i in range(2,num):
        if num%i==0:
           f=False
           break 
     if f:
       return True
     else:
       return False    


def reverse(num):
    temp=num
    rev=0
    while temp>0:
       rem=temp%10
       rev=rev*10+rem
       temp //= 10
    return rev

def factorial(num):
    temp=num
    pro=1
    for i in range(1,num+1):
       pro*= i
    return pro

def factors(num):
    temp=num
    fact=[]
    for i in range(1,num):
        if temp%i==0:
           fact.append(i)
    return fact

while True:
   print("""
MENU

1. Check Perfect Number
2. Check Prime Number
3. Find Reverse of a Number
4. Calculate Factorial
5. Display Factors of a Number
6. Exit
""")
   choice= int(input("enter your choice"))
    
   if choice == 1:
        num=int(input("enter the number"))
        x= perfect(num)
        if x==True:
           print(num,"is perfect ")
        else:
           print(num,"is not perfect")

   elif choice == 2:
       num=int(input("enter the number"))
       x= prime(num) 
       
       if x==True:
           print(num,"is prime ")
       else:
           print(num,"is not prime")

   elif choice == 3:
        num=int(input("enter the number"))
        x=reverse(num)
        print("reverse of a number is ",x)
   elif choice == 4:
        num=int(input("enter the number"))
        x=factorial(num)
        print("factorial is ",x)
   elif choice == 5:
        num=int(input("enter the number"))
        x=factors(num)
        print("factors are ",x) 
   elif choice == 6:
        print("thankyou")
        break
   
       
    
        
