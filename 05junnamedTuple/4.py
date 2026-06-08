

'''
=====================================================================
QUESTION 4: ONLINE SHOPPING ORDERS
==================================

An online shopping company stores customer orders using NamedTuple.

Fields:
order_id, customer_name, product_name, amount

Requirements:

1. Read N order records from the user and store them in a list of NamedTuples.
2. Display all order details.
3. Find and display the order having the highest amount.
4. Calculate and display total sales.
5. Count the number of orders whose amount is greater than ₹10,000.

=====================================================================
'''

from collections import namedtuple

Order = namedtuple("Order",
                   ["order_id", "customer_name",
                    "product_name", "amount"])

n = int(input("Enter number of orders: "))

orders = []

for i in range(n):
    print("\nEnter details of Order", i + 1)

    order_id = input("Enter Order ID: ")
    customer_name = input("Enter Customer Name: ")
    product_name = input("Enter Product Name: ")
    amount = int(input("Enter Amount: "))

    orders.append(
        Order(order_id,
              customer_name,
              product_name,
              amount)
    )

# Display all orders
print("\nAll Order Details:")
for i in orders:
    print(i.order_id,
          i.customer_name,
          i.product_name,
          i.amount)

# Highest value order
highest = orders[0]

for i in orders:
    if i.amount > highest.amount:
        highest = i

print("\nHighest Value Order:")
print(highest.order_id,
      highest.customer_name,
      highest.product_name,
      highest.amount)

# Total sales
total_sales = 0

for i in orders:
    total_sales += i.amount

print("\nTotal Sales:")
print(total_sales)

# Orders above 10000
count = 0

for i in orders:
    if i.amount > 10000:
        count += 1

print("\nOrders Above ₹10,000:")
print(count)