import pandas as pd 

#a) Create a Pandas Series using the given rainfall data and display the Series.
rainfall = pd.Series( [12, 0, 25, 8, 45, 0, 18], index=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'] )
print("rainfall")
print(rainfall)

#b) Display the values and index labels of the Series separately.
print(rainfall.values)
print(rainfall.index)

#c) Retrieve the rainfall recorded on Wednesday using its index label.
print("wednesday:",rainfall['Wednesday'])

#d) Retrieve the rainfall recorded from Tuesday to Friday using slicing.
print("rainfall recorded from Tuesday to Friday: ")
print(rainfall['Tuesday':'Friday'])

#e) Display the days on which rainfall was greater than 15 mm using Boolean indexing.
print(rainfall[rainfall>15])

#f) Calculate the total rainfall recorded during the week.
print("Total: ",rainfall.sum())

#g) Calculate the average, maximum and minimum rainfall using appropriate Series methods.
print("Avg: ",rainfall.mean())
print("Max: ",rainfall.max())
print("Min: ",rainfall.min())

#h) Add 5 mm to the rainfall recorded on each day and display the updated Series.
rainfall+=5
print("Updated series: ",rainfall)

#i) Identify the days on which no rainfall was recorded.
print('The days on which no rainfall was recorded.')
print(rainfall[rainfall==0])

#j) Add a new entry named Monday (Next Week) with 30 mm rainfall.
rainfall['Monday (Next Week)']=30

#k) Delete the rainfall record for Saturday.
rainfall.drop('Saturday')

#l) Sort the Series based on rainfall values in descending order.
print("Sorted Series based on rainfall values in descending order")
print(rainfall.sort_values(ascending=False))

#m) Sort the Series based on the day labels in alphabetical order.
print(" Sorted Series based on the day labels in alphabetical order")
print(rainfall.sort_index())
