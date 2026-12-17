import keyword
l=[]
f = open("code.txt", "r")
for line in f:
    l.append(line.strip())
f.close()
key=[]
for i in l:
    if not i.startswith("#"):
        words=i.split()
        for j in words:
            if keyword.iskeyword(j):
                key.append(j)
print(key)
        
        
