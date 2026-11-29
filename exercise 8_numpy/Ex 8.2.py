import numpy as np
c = np.array([ 
    [250, 300, 280, 350], 
    [180, 220, 200, 240], 
    [400, 380, 420, 450], 
    [150, 170, 160, 190], 
    [320, 340, 310, 360] ]) 
#a) Display the dimensions, shape, size and data type of the recorded data. 
print("shape",c.shape)
print("size",c.size)
print("dimension",c.ndim)
print("Data type",c.dtype)

#b) Extract the calorie values of the third member across all workout sessions and the values recorded during the first two sessions for all members. 
print("Third member: ",c[2])
print("Data of first two sessions :",c[::,:2:])

#c) Calculate the total calories burned by each member. 
print("The total calories burned by each member:")
total_cal=np.sum(c,axis=1)
print(total_cal)

#d) Identify the member who burned the maximum total calories and the member who burned the minimum total calories. 
print("the member who burned the maximum total calories: ",np.argmax(total_cal)+1)
print("the member who burned the minimum total calories: ",np.argmin(total_cal)+1)

#e) Calculate the total calories burned by all members during each workout session and identify the session with the highest total. 
print("The total calories burned in each session:")
total_perday=np.sum(c,axis=0)
print(total_perday)
print("the session where the maxximum calories were burnt: ",np.argmax(total_perday)+1)

#f) Display the complete workout records of members whose total calorie expenditure exceeded 1200. 
print("the complete workout records of members whose total calorie expenditure exceeded 1200.")
more=np.where(total_cal>1200)
for i in more:
    print(c[i])

#g) Identify the workout session in which the highest individual calorie expenditure was recorded, along with the corresponding member index.
print("the workout session in which the highest individual calorie expenditure was recorded, along with the corresponding member index.")
row, col = np.unravel_index(np.argmax(c), c.shape)
print("The session: ",col)
print("The person", row)