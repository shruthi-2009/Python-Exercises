'''Write a function calculate_bill(units, rate=8) to calculate an electricity bill. The function should 
compute the energy cost as units × rate. If the units consumed exceed 300, add an additional 10% 
surcharge on the energy cost (10% of units × rate). Then add a fixed meter maintenance charge of 
₹50 to get the final bill amount and return it. Call the function twice: using only the units (default rate 
of ₹8 applied) and using units and a different rate, with units above 300 '''
def calculate_bill(units,rate):
    energy_cost= units*rate
    if units>300:
        energy_cost+=((0.1*units)*rate)
    final_amt= energy_cost+50
    return final_amt
u1=float(input("Enter the units: "))
fin1= calculate_bill(u1,8)
print("The final cost(with rate=8)= ",fin1)
u2=float(input("Enter the units(units>300): "))
r=float(input("Enter the rate: "))
fin1= calculate_bill(u2,r)
print("The final cost(with rate=",r,")= ",fin1)
