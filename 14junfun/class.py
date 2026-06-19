
def sum(a,b):
  c=a+b
  return c 
  
def sub(a,b):
  c=a-b
  return c

def mul(a,b):
  c=a*b
  return c

def main():
  while True:
     print("""
         1.sum
         2.sub
         3.mul
         """)
     choice=int(input("enter choice"))
     x=int(input("enter 1st num"))
     y=int(input("enter 2nd num"))
     if choice == 1:
       print(sum(x,y))
      
     elif choice == 2:
        print(sub(x,y))
     elif choice == 3:
        print(mul(x,y))
main()

