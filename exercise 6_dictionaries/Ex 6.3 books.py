'''A bookstore maintains the following dictionary: 
books = {"Python": 450, "Java": 500, "C": 300} '''

books = {"Python": 450, "Java": 500, "C": 300}

#a) Add C++ with a price of ₹400.
books["C++"]=400

#b) Update the price of Python to ₹480.
books["Python"]=480

#c) Remove C using pop().
books.pop("C")

#d) Display the number of books and check whether Java is present.
print("No.of books= ",len(books))
if "Java" in books:
    print("Java book is present")
    
#e) Use update() to add SQL priced at ₹350.
books.update({"SQL": 350})
    
#f) Create a copy of the dictionary, clear the copied dictionary, and display it.
copyd=books.copy()
copyd.clear()
