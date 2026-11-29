'''Write a Python program to read code.txt and display the Python keywords present in the file using 
the keyword module.'''
import keyword

f = open("code.txt", "r")
content = f.readlines()
f.close()

l = []

for i in content:
    if i.strip().startswith("#") or not i.strip():
        continue
    else:
        w = i.split()
        for j in w:
            if keyword.iskeyword(j):
                l.append(j)

print(l)
