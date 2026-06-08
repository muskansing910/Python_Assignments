'''
=====================================================================
QUESTION 6: ELECTRONICS STORE PRODUCT ANALYSIS
==============================================

NOTE: Using Tuple Only

Tuple Format:
(product_id, product_name, price)

Requirements:

1. Read N product details from the user and store them as tuples in a list.
2. Display all product details.
3. Find and display the costliest product.
4. Find and display the cheapest product.
5. Calculate and display the average price of all products.
6. Display all products whose price is greater than ₹50,000.
=====================================================================
'''

n = int(input("Enter number of products: "))

products = []

for i in range(n):
    print("\nEnter details of Product", i + 1)

    product_id = input("Enter Product ID: ")
    product_name = input("Enter Product Name: ")
    price = int(input("Enter Price: "))

    products.append((product_id, product_name, price))

# Display all products
print("\nAll Products:")
for i in products:
    print(i)

# Costliest product
costliest = products[0]

for i in products:
    if i[2] > costliest[2]:
        costliest = i

print("\nCostliest Product:")
print(costliest)

# Cheapest product
cheapest = products[0]

for i in products:
    if i[2] < cheapest[2]:
        cheapest = i

print("\nCheapest Product:")
print(cheapest)

# Average price
total = 0

for i in products:
    total += i[2]

average = total / len(products)

print("\nAverage Price:")
print(average)

# Products above 50000
print("\nProducts Above ₹50,000:")

found = False

for i in products:
    if i[2] > 50000:
        print(i)
        found = True

if found == False:
    print("No products found above ₹50,000.")
