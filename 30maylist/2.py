'''
2. First Repeating Number
=========================

Scenario

A security system logs employee IDs.

Find the first ID that repeats in the list.

Requirements

* Read N and list elements from user
* Find the first repeating number
* If no repeating number exists, display an appropriate message

Test Case 1

Input:


Output:
First Repeating Number = 3

Test Case 2

Input:
[1, 2, 3, 4]

Output:
No Repeating Number Found

---

===================================================================='''
arr=[10, 5, 4,3,4, 3]

prev=[]
rep=False
for i in arr:
  
    if i in prev:
       rep=True
       print("First Repeating Number =",i)
       break 
    else:
      prev.append(i)   
if rep==False:
   print("No Repeating Number Found")
