expenses = [ 
("Food", 450), 
("Transport", 300), 
("Accommodation", 1500), 
("Shopping", 800), 
("Food", 250), 
("Transport", 200), 
("Food", 350) 
]
d={}
for i,c in expenses:
    if i not in d:
        d[i]=c
    else:
        d[i]=d[i]+c
print(d)

f=open("sample.txt","a+")
content=""
for k,v in d.items():
    content+=f"{k}:{v}\n"
f.write(content)
f.close()
    
    
