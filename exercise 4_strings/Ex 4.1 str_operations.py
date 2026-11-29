MyString = "Data Science 2026" 
print(MyString[0:4]) #slicing
print(MyString[len(MyString)-1]) #last charecter
print(MyString[-6:-1]) 
print(2 * MyString) #repeating strings 
print(MyString[::-2]) 
print(MyString[:4] + MyString[4:]) 
print(MyString.swapcase()) #swaps lower case to upper and vice versa 
print(MyString.startswith("Data")) #checks if the string starts with Data 
print(MyString.endswith("2026")) #checks if the string ends with 2026
print(MyString.upper()) #prints everything in upper case
print(MyString.lower()) #prints everything in lower case
print(MyString.count("a")) #COUNTS THE NUMBER OF A IN THE STRING
print(MyString.find("Science")) #returns the index of s
print(MyString.index("Data")) #returns the index of d
print(MyString.replace("Science", "Analytics")) 
print(MyString.split(" ")) 
print(MyString.isalpha()) 
print("2026".isdigit()) 
print("Data2026".isalnum()) 
