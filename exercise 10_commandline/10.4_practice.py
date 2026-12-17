e= [ 
("Food", 450), 
("Transport", 300), 
("Accommodation", 1500), 
("Shopping", 800), 
("Food", 250), 
("Transport", 200), 
("Food", 350) 
] 
total=0
for name,cost in e:
    total=total+cost
print("total expense",total)
d={}
for name,cost in e:
    if name in d.keys():
        d[name]+=cost
    else:
        d[name]=cost
print(d)

f=open("expense.txt","w")
content=f"{d}"
f.write(content)
f.close()
