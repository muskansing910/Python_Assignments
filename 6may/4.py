'''
4. Electricity Bill Management System

You are developing an Electricity Bill Management System for a power distribution company. The system helps calculate electricity bills for customers based on their unit consumption.

Sometimes, the operator may try to calculate the bill or apply surcharge before entering the number of units consumed. Your system must handle such situations properly.

👉 Important Condition:
If units are not entered, the system should display:
"Please enter units consumed first"
and should not perform further calculations.

The system should be menu-driven and must continue running until the user selects Exit. All operations should be handled using match-case.

Menu Options:
1 → Enter Units Consumed
2 → Calculate Bill Amount

* First 100 units → ₹5 per unit
* Next 100 units → ₹7 per unit
* Above 200 units → ₹10 per unit
  3 → Apply Surcharge
* If bill > 2000 → 10% surcharge
* Otherwise → 5% surcharge
  4 → Display Final Bill
  5 → Exit

---

Sample Run 1:
Input:
Enter your choice: 2

Output:
Please enter units consumed first

---

Sample Run 2:
Input:
Enter your choice: 1
Enter units consumed: 250

Output:
Units recorded successfully

---

Sample Run 3:
Input:
Enter your choice: 2

Output:
Bill Amount: 1700

(Explanation: 100×5 = 500, 100×7 = 700, 50×10 = 500 → Total = 1700)

---

Sample Run 4:
Input:
Enter your choice: 3

Output:
Surcharge: 85

---

Sample Run 5:
Input:
Enter your choice: 4

Output:
----- Final Bill -----
Units: 250
Bill Amount: 1700
Surcharge: 85
Total Payable: 1785

---

Sample Run 6 (Invalid Choice):
Input:
Enter your choice: 9

Output:
Invalid choice. Please try again.

---

Sample Run 7 (Exit):
Input:
Enter your choice: 5

Output:
Exiting system... Thank you!

---'''
unit=None
while True:
  print("Menu Options:")
  print("1 → Enter Units Consumed")
  print("2 → Calculate Bill Amount")

  print("3 → Apply Surcharge")
  print("4 → Display Final Bill")
  print("5 → Exit")
#* If bill > 2000 → 10% surcharge
#* Otherwise → 5% surcharge
  choice=int(input("enter the choice"))
  
  match choice:
     case 1:
        unit=int(input("enter unit consumed"))
        print("units recorded successfully")
     case 2:
        if unit is None:
           print("Please enter units consumed first")
        else:
           if unit<=100:
              bill=unit*5
              print("bill amount = ",bill)

           elif unit>=101 and unit<=200:
              bill=500+(unit-100)*7
              print("bill amount = ",bill)

           else:
              bill=1200+(unit-200)*10
              print("bill amount = ",bill)
     case 3:
          if unit is None:
             print("Please enter units consumed first")
          else:
             if bill>2000:
                surcharge=0.10*bill
                print("surcharge= ",surcharge)
             else:
                surcharge=0.05*bill
                print("surcharge= ",surcharge)

     case 4:
           if unit is None:
             print("Please enter units consumed first")
           else:
             final_bill=surcharge + bill
     case 5:
           print("exiting the program ")
   
     case _:
           print("invalid choice")
           

