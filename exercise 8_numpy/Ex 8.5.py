import numpy as np
c = np.array([ 
    [12, 15, 14, 18], 
    [20, 22, 19, 25], 
    [8, 10, 9, 11], 
    [25, 28, 30, 27], 
    [15, 17, 16, 19] ])

#a) Display the dimensions, shape, size and data type of the consumption array.
print("shape",c.shape)
print("size",c.size)
print("dimension",c.ndim)
print("Data type",c.dtype)


#b) Extract the consumption records of the fourth household and the readings recorded on the first two days for all households.
print("4th house: ",c[3])
print("day1 and day2: ",c[::,0:2:1])

#c) Add the consumption records of a new household [18, 20, 22, 24] to the existing dataset.
c=np.append(c,[[18, 20, 22, 24]],axis=0)
print(c.shape)

#d) Insert a new day's readings [16, 24, 12, 32, 20, 25] into the updated dataset.
updated = np.append(updated, [[16], [24], [12], [32], [20], [20]], axis=1)
print("After adding new day:")
print(updated)

#e) Remove the records of the third household from the original dataset and display the resulting array.
c = np.delete(c,2,axis=0)
print('Record removed')
print(c)

# f) Households with consumption greater than 25 on any day
print("Households with consumption > 25:", np.where(np.any(c > 25, axis=1))[0])

# g) Households with any reading matching 10, 20 or 30
print("Households matching [10, 20, 30]:", np.where(np.any(np.isin(c, [10, 20, 30]), axis=1))[0])


