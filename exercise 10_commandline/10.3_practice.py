m= [ 
(101, "Arun", 12), 
(102, "Priya", 8), 
(103, "Karthik", 15), 
(104, "Meena", 5), 
(105, "Rahul", 10) 
]
for i in range(0,len(m)):
    print("id: ",m[i][0])
    print("Name: ",m[i][1])
    print("Games Played: ",m[i][2])

d={}
for id,name,games in m:
    d[id]=(name,games)
print(d)    

for id,name,games in m:
    fee= games*100
    d[id]=(name,games,fee)
print (d)

for i in d:
    print("id: ",i)
    print("Name: ",d[i][0])

#max game played:
g=-1
for i in range(0,len(m)):
    game=m[i][2]
    if game>g:
        g=game
        maxid=m[i][0]
print("The player details with max games played is:",d[maxid] )

f=open("members.txt","a+")
for i in d:
    str=f"id: {i} \n Name: {d[i][0]} \n---------------"
    f.write(str)

print(f.read())
f.close()