'''A text file t1.txt contains alphanumeric characters. Open the file in a suitable mode that allows both 
reading and writing without closing it between operations. Append lines to the file, read the 
complete contents, and count the uppercase letters, lowercase letters, and digits.'''
f=open("ebook.txt", "a+")
f.write("This is a newline 123")
f.seek(0,0)
content=f.read()
d=0
l=0
u=0
for i in content:
    if i.isdigit():
        d+=1
    if i.islower():
        l+=1
    if i.isupper():
        u+=1
print("Uppercase letters: ",u)
print("Lowercase letters: ",l)
print("Digits: ",d)
        
        
