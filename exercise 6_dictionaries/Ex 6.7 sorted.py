products = {"Laptop": 55000, "Mouse": 700, "Keyboard": 1500, "Monitor": 12000, 
"Webcam": 2500}

#a) Sort the dictionary by product name in ascending order.
print(dict(sorted(products.items())))

#b) Sort it by product name in descending order.
print(dict(sorted(products.items(), reverse=True)))

#c) Sort it by price in ascending order.
sorted_price_asc = dict(sorted(products.items(), key=lambda x: x[1]))
print(sorted_price_asc)

#d) Sort it by price in descending order.
sorted_desc= dict(sorted(products.items(), key=lambda x: x[1], reverse=True))
print(sorted_desc)

#e) Display the most expensive and least expensive products
for k,v in sorted_price_asc.items():
    print("Least Expensive: ",k)
    break
for k,v in sorted_desc.items():
    print("Most Expensive: ",k)
    break

