#a) Create a Pandas DataFrame using the given dictionary.
import pandas as pd 
data = { 
'Consumer_ID': [101, 102, 103, 104, 105, 106, 106, 107], 
'Consumer_Name': ['Arun', 'Priya', 'Kumar', 'Divya', 
'Rahul', 'Meena', 'Meena', 'Suresh'], 
'Area': ['Adyar', 'Velachery', 'Tambaram', 'Adyar', 
'Velachery', 'Tambaram', 'Tambaram', 'Adyar'], 
'Units_Consumed': [250, None, 180, 320, None, 210, 210, 280], 
'Bill_Amount': [1250, 900, None, 1600, 1100, None, None, 1400], 
'Billing_Month': ['January', 'January', 'January', 'January', 
'February', 'February', 'February', 'February'] 
} 
df = pd.DataFrame(data)
print("Data frame created")

#b) Display all the column names in the DataFrame.
print("Columns: ",df.columns)

#c) Display the dimensions of the DataFrame and identify the number of rows and columns.
print('Dimension: ',df.shape)
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

#d) Display the first five and last three records of the DataFrame.
print('First 5: ',df.head())
print('Last 3: ',df.tail(3))

#e) Display the data types of all columns and generate descriptive statistical information using describe().
print(df.dtypes)
print(df.describe())

#f) Retrieve the Consumer_Name, Area and Units_Consumed columns.
print('Retriving the Consumer_Name, Area and Units_Consumed columns.')
a=df.loc[:,"Consumer_Name":"Units_Consumed"]
print(a)

#g) Display the records of consumers whose electricity consumption is greater than 200 units. 
print("The records of consumers whose electricity consumption is greater than 200 units. ")
print(df.loc[df["Units_Consumed"] > 100, : ])
