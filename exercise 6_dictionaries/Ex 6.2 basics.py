student = {"Name": "Priya", "Age": 19, "Department": "CSE", "Mark": 92} 
#a) Display all keys and values separately.
for k,v in student.items():
    print("keys: ",k)
    print("value: ",v)
    
#b) Display all key-value pairs using items().
print("Key-Value pairs:", list(student.items()))

#c) Use a for loop to display each entry in the format Name : Priya.
for k,v in student.items():
    print(k," : ",v)
   
