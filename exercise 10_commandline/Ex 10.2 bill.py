import sys

#getting details
name=sys.argv[1]
pro_name=sys.argv[2]
unit_price=sys.argv[3]
qua=sys.argv[4]

# Calculate purchase amount
total = unit_price * qua

# Calculate discount
if total >= 10000:
    discount = total * 0.15
elif total >= 5000:
    discount = total * 0.10
elif total >= 2000:
    discount = total * 0.05
else:
    discount = 0

# Calculate final bill
final_bill = total - discount

# Display details
print("Customer Name  :", name)
print("Product Name   :", pro_name)
print("Unit Price     :", unit_price)
print("Quantity       :", qua)
print("Purchase Amount:", total)
print("Discount Amount:", discount)
print("Final Bill     :", final_bill)
