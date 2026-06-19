'''#class
exa1
def sum():  
    a=10
    b=20
    c=a+b
    print("sum = ",c)

sum()
-----------------------------
exa2.

def sum(a,b):  
    c=a+b
    print("sum = ",c)

sum(10,20)
-----------------------------------
exa3.
def welcome():
    print("welcome")
def hello():
    print("hello")
    welcome()
def sum(a,b):
     c=a+b
     hello()
     print("sum is ",c)
sum(10,20)
----------------------------------------------------
exa4
def welcome(name):
    print("welcome =",name  )
def hello(name):
    print("hello ",name) 
    welcome(name)
    print("good bye")
hello("deepika")
---------------------------------------------------
exa5.

types of parameter -- python has 5 main types f parameter:
	1.positonal 
        2.keyword
        3.defualt arguments
        4.variable lenght arguments(*args)
	5.keyword variable length arguments(**kwargs)
1.positional arguments-this arguments are assigned based on thier position
-------------------------------------------------------------------
exa.

def hello(name,age):
          print("name is ",name ,"and age",age)
  
hello("deepika",30)
-------------------------------------------------------------------
### return
===============
This used inside the function to send a value to a caller or calling function .

def sum(a,b):
    c=a+b
    return c
def mul(a,b):
    c=a*b
    return c
def mainlogic():
    x=sum(10,20)
    y=mul(10,20)
    print("sum = ",x)
    print("mul = ",y)
mainlogic()
-----------------------------------'''

