product = ("Wireless Mouse", "Electronics", 799, 4.5) 

#a) Display the product name and price using tuple indexing. 
print("name:",product[0])
print("price:",product[2])

#b) Display the category and rating using tuple slicing. 
print("category and rating",product[1:4:2])

#c) Ask the user to enter a value and check whether it is present in the tuple.
v = input("Enter a value: ")
for i in product:
  if v == str(i):
    print("value present")
    break
  else:
    print("value not present")
  
#d) Display the number of elements in the tuple. 
print(len(product))
  
#e) Unpack the tuple into separate variables and display the product details as a meaningful sentence. 
name, category, price, rating = product
print(f"e) The '{name}' belongs to the {category} department, is priced at ₹{price}, and a rating of {rating} stars.\n")

#f) Create another tuple containing the discount percentage and stock availability, and concatenate it with the product tuple to create a new tuple.
new = (15, "In Stock") 
new_product = product + new
print(new_product)