'''Write a Python program to read the Python code stored in code.txt and copy it to recordcode.txt, 
excluding comment lines that begin with #. '''
f1=open("code.txt", "r")
f2=open("recordcode.txt", "w")
s= f1.readline()
while(s):
    if s.startswith("#"):
        s=f1.readline()
    else:
        f2.write(s.strip())
        s=f1.readline()
f2.close()
f=open("recordcode.txt", "r")
content=f.read()
print(content)
