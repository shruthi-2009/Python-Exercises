'''Write the following functions for online shopping application: 
• calculate_subtotal(*prices), accepts a variable number of product prices and returns the subtotal. 
• calculate_discount(amount, discount=5), calculates discount using a default discount rate of 5%. 
• calculate_tax(amount, tax_rate=18), calculates the GST using a default tax rate of 18%. 
• generate_bill(...), returns the discount, tax, and final amount. '''
def total(*p):
    s=0
    for i in p:
        s=s+i
    return s
t=total(10,20,30,40)
print(t)
