train = ( 
    (12601, "Chennai Express", "Bengaluru", "06:00"), 
    (12602, "Coastal Express", "Hyderabad", "08:30"), 
    (12603, "City Express", "Coimbatore", "10:15"), 
    (12604, "Intercity Express", "Madurai", "14:00") 
)
print(train[0][1],train[0][2])
for no,na,de,ti in train:
    print(f"name: {na}, destination: {de}")
d=input("enter")
for i in train:
    if d==i[2]:
        num,name,pla,time = i
        print(name)