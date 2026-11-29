'''Write a Python program to read a string from the user and check whether the string is a palindrome.'''
s=input("Enter a sring: ")
rev=s[::-1]
if rev==s:
    print("The given string is a palindrome")
else:
    print("Not a palindrome")
