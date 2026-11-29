# Python program to read and display the contents of a text file named ebook.tx
f=open("ebook.txt", "r")
content=f.read()
print(content)
f.close()
