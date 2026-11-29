'''Write a Python program to read a string and count the number of: Uppercase letters, Lowercase 
letters, Digits, Special characters '''
s=input("Enter a string: ")
u=0
l=0
d=0
sp=0
c=len(s)#total no.of charecters
for i in s:
    if (i.isupper()==True):
        u+=1
    if (i.islower()==True):
        l+=1
    if (i.isdigit()==True):
        d+=1
sp=c-(u+l+d)
print("There are ", u," upper case letters", l," lower case letters", d," digits and ", sp," special charecters.")
