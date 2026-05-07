#
#
# 10.
# Lift Mode Operation – Advanced Smart Elevator System
#
# A smart building elevator works in multiple intelligent modes based on the mode number entered by the control panel.
# The system must automatically execute floor movement instructions using loops.
#
# Write a program:
#
# - If mode = 1
#   Normal Up Mode activated.
#   Read current floor and destination floor.
#   Print all floors from current to destination in ascending order.
#
# - Else if mode = 2
#   Down Mode activated.
#   Read current floor and destination floor.
#   Print all floors from current to destination in descending order.
#
# - Else if mode = 3
#   Energy Saving Mode activated.
#   Read destination floor.
#   Lift starts from ground floor (0) and stops only on alternate floors till destination.
#
# - Else
#   Emergency Mode activated.
#   Print "Emergency Alarm" 4 times using loop.
#
# Input:
# 3
# 6
#
# Output:
# 0 2 4 6
#
#
# Input:
# 1
# 2
# 7
#
# Output:
# 2 3 4 5 6 7
#
#
# Input:
# 2
# 8
# 3
#
# Output:
# 8 7 6 5 4 3
#
#
# Input:
# 5
#
# Output:
# Emergency Alarm
# Emergency Alarm
# Emergency Alarm
# Emergency Alarm
print("1 for Normal Up Mode")
print("2 for Normal Down Mode")
print("3 for Energy Saving Mode")
ch=int(input("enter your choice"))
if ch==1:
     n=int(input("enter the current floor"))
     m=int(input("enter the destination floor"))
     for i in range(n,m+1):
        print(i)

elif ch==2:
     n=int(input("enter the current floor"))
     m=int(input("enter the destination floor"))
     for i in range(n,m-1,-1):
        print(i)
elif ch==3:
     m=int(input("enter the destination floor"))
     position=0
     for i in range(0,m+1):
         if i%2==0:
           print(i)
else:
     n=int(input("emergency alarm"))
