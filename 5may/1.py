'''
1. Smart Shopping Mall Discount System
A shopping mall offers discounts based on customer type and purchase amount.
If the customer is premium, they get 20% discount when the amount is more than 5000, otherwise 10%.
If the customer is regular, they get 10% discount when the amount is more than 3000, otherwise 5%.
Write a program to calculate the final payable amount using inline if only.

'''

num = int(input("enter the amount"))


customer=input("enter the customer type(premium/regular)").lower()

discount=(0.20 if num>5000 else 0.10 ) if customer=="premium" else (0.10 if num>3000 else 0.5 )

discount_amount=num*discount 

print("discount applied = ",discount_amount)
final_amount=num-discount_amount
print("final payable amount = ",final_amount)
