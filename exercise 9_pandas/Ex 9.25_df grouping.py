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

# a) Group the consumer records based on the Area column using groupby()
grouped_by_area = df.groupby('Area')
print("a) Grouped Object by Area:")
print(grouped_by_area.groups)
print("-" * 50)

# b) Calculate the average electricity consumption in each area
avg_units_per_area = df.groupby('Area')['Units_Consumed'].mean()
print("b) Average electricity consumption in each area:")
print(avg_units_per_area)
print("-" * 50)

# c) Calculate the total electricity units consumed during each billing month
total_units_per_month = df.groupby('Billing_Month')['Units_Consumed'].sum()
print("c) Total electricity units consumed during each billing month:")
print(total_units_per_month)
print("-" * 50)

# d) Count the number of consumer records in each area
consumer_count_per_area = df.groupby('Area')['Consumer_ID'].count()
print("d) Number of consumer records in each area:")
print(consumer_count_per_area)
print("-" * 50)

# e) Use agg() to calculate the average and maximum electricity consumption and the total bill amount for each area in a single operation
area_summary = df.groupby('Area').agg({
    'Units_Consumed': ['mean', 'max'],
    'Bill_Amount': 'sum'
})
print("e) Summary using agg() for each area:")
print(area_summary)