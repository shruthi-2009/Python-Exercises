train= ((12601, "Chennai Express", "Bengaluru", "06:00"), 
    (12602, "Coastal Express", "Hyderabad", "08:30"), 
    (12603, "City Express", "Coimbatore", "10:15"), 
    (12604, "Intercity Express", "Madurai", "14:00"))

#a) Display the train name and destination of the first train.
print(train[0][1], train[0][2])

#b) Display the complete details of the third train using indexing.
for i in range(0,len(train[2])):
    print(train[2][i])

#c) Unpack the details of each train into separate variables and display them in a meaningful format.
for no, name, destination, time in train:
    print("Train No: ",no)
    print("Name: ",name)
    print("To: ",destination)
    print("Time: ",time)
               
#d) Ask the user to enter a destination and display the details of the train travelling to that destination
d=input("Enter your destination: ")
for i in range(len(train)):
    if train[i][2]==d:
        print(train[i])
        break
else:
    print("No train available")

#e) Display the train numbers of all trains using the nested tuple.
num=()
for i in range(len(train)):
    n=train[i][0]
    num=num+(n,)
print(num)

#f) Display the total number of trains in the schedule.
print(len(train))
