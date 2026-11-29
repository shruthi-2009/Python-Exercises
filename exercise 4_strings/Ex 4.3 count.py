'''Write a Python program to read a string and a character from the user and find the number of times 
the character occurs in the string without using the built-in count() method.'''
s=input("Enter s string: ")
c=0
char=input("Enter a character: ")
for i in s:
    if i==char:
        c=c+1
print("The number of characters in this string= ",c)
