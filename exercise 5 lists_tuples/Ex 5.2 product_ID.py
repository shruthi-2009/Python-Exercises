"""A supermarket scanner records the product ID every time an item is scanned. Sometimes the same 
product is scanned more than once. Consider the following list:  
products = [101, 102, 103, 101, 104, 102, 105, 101] 
Write a Python program to create a new list containing only the product IDs that occur more than 
once. Each repeated product ID should appear only once in the new list."""
products = [101, 102, 103, 101, 104, 102, 105, 101]
lst=[]
new=[]
for i in products:
    if products.count(i)>1:
        if i not in lst:
            lst.append(i)
print(lst)
