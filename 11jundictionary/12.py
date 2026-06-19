'''12.

=========================================
ONLINE FOOD DELIVERY ANALYSIS
=============================

orders = [
"Pizza",
"Burger",
"Pizza",
"Pasta",
"Burger",
"Pizza",
"Pasta"
]

Write a program to:

* Count orders of each food item.
* Find the most ordered item.

Sample Output:
Pizza : 3
Burger : 2
Pasta : 2

Most Ordered : Pizza

---'''

orders = [
"Pizza",
"Burger",
"Pizza",
"Pasta",
"Burger",
"Pizza",
"Pasta"
]

d={}

for x in orders:
   d[x]=d.get(x,0)+1
print(d)

o=list(d)[0]
most=d[o]
print(most)

for k in d:

   if d[k] > most:
      most=d[k]
      o=k
print(o)