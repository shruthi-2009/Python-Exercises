'''Write a function book_ticket(name, num_tickets, price_per_ticket=250) that calculates the total cost 
of movie tickets booked, where the price per ticket has a default value of ₹250. The function should 
return the customer's name and the total amount payable. Call the function using keyword arguments, 
in an order different from the function definition, once using the default price and once with a 
different price specified. '''
def book_ticket(name, num_tickets, price_per_ticket=250):
    total=num_tickets*price_per_ticket
    return total
print("Price per ticket: 250 rs")
n1=input("Enter name: ")
num1=int(input("Enter the no.of tickets: "))
tot1=book_ticket (num_tickets=num1,name=n1)
print("name: ",n1)
print("Total amount= ",tot1)
print("Price per ticket: 300 rs")
n2=input("Enter name: ")
num2=int(input("Enter the no.of tickets: "))
tot2=book_ticket (num_tickets=num2,name=n2,price_per_ticket=300)
print("name: ",n2)
print("Total amount= ",tot2)
