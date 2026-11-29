"""A data analyst wants to generate different groups of numbers from a given range. Write a 
Python program using list comprehension to create the following lists: 
• A list containing numbers from 1 to 50. 
• A list containing only the even numbers from 1 to 50. """
l1=[i for i in range(1,51)]
print(l1)
l2=[j for j in range(2,51,2)]
print(l2)
"""b) An online store maintains the prices of products in a list. Write a Python program using list 
comprehension to perform the following tasks. 
prices = [250, 799, 1200, 450, 999, 1500, 350, 2000] 
• Create a list containing only products priced above ₹1000. 
• Create a list containing prices after applying a 10% discount."""
prices = [250, 799, 1200, 450, 999, 1500, 350, 2000]
b1=[a for a in prices if (a>1000)]
print(b1)
b2=[(b-((0.1)*b)) for b in prices]
print(b2)
