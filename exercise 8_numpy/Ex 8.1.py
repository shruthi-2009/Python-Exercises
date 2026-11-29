import numpy as np
sales = np.array([120, 85, 150, 60, 120, 200])

#a) Display the sales data along with its dimensions, shape and size.
print("shape",sales.shape)
print("size",sales.size)
print("dimension",sales.ndim)
print("Data type",sales.dtype)

#b) Display the sales quantities of the first three and last two products.
print("First three products",sales[:3])
print("Last two products",sales[-2:])

#c) Calculate the total quantity of products sold and the difference between the highest and lowest sales quantities. 
total_sales = np.sum(sales)
sales_diff = np.max(sales) - np.min(sales)
print("Total quantity sold:", total_sales)
print("Difference between highest and lowest:", sales_diff)

#d) Arrange the sales quantities in ascending and descending order. 
ascending_sales = np.sort(sales)
descending_sales = np.sort(sales)[::-1]
print("Ascending order:", ascending_sales)
print("Descending order:", descending_sales)

#e) Identify the unique sales quantities and determine the indices of products arranged in ascending order of sales. 
unique_sales = np.unique(sales)
ascending_indices = np.argsort(sales)
print("Unique sales quantities:", unique_sales)
print("Indices in ascending order:", ascending_indices)

#f) Display the sales quantities of products that sold more than 100 units.
above_100 = sales[sales > 100]
print("Sales quantities > 100:", above_100)

#g) Identify the indices of products whose sales were below 100 units and identify the products with the highest and lowest sales. 
below_100_indices = np.where(sales < 100)[0]
highest_index = np.argmax(sales)
lowest_index = np.argmin(sales)
print("Indices of sales < 100:", below_100_indices)
print(f"Highest sale: {sales[highest_index]} at index {highest_index}")
print(f"Lowest sale: {sales[lowest_index]} at index {lowest_index}")