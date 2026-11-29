import numpy as np
a = np.array([ 
    [85, 92, 110, 95, 105], 
    [120, 135, 128, 140, 132], 
    [65, 70, 75, 68, 72], 
    [155, 160, 148, 170, 165] ])

#a) Display the dimensions, shape and size of the AQI data.
print("shape",a.shape)
print("size",a.size)
print("dimension",a.ndim)

#b) Extract the AQI readings of the second monitoring station and the readings recorded on the fourth day across all stations.
print("Revenue by 2nd station: ",a[1])
print("day4: ",a[::,3:4:1])

#c) Identify all AQI readings greater than 150.
b=a[a>150]
print("readings more than 150: ",b[0])

#d) Identify the row and column positions of all readings greater than 150.
print(np.where(a>150))

#e) Display the complete records of monitoring stations where at least one day's AQI reading exceeded 150.
b=np.where(a>150)[0]
print("complete records of monitoring stations where at least one day's AQI reading exceeded 150",a[b])

#f) Identify the monitoring station with the maximum individual AQI reading and display its complete five-day record.
print("Staqtion with Highest aqi: ",np.argmax(np.sum(a,axis=1)))
print("Its revenue records", a[np.argmax(np.sum(a,axis=1))])

#g) Count the number of days on which each monitoring station recorded an AQI greater than 100
for i in range(0,4):
    print("staion ",i)
    print("the number of days on which station recorded an AQI greater than 100: ",len(a[i][a[i]>100]))
