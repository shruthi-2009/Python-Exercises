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

# a) Calculate the average electricity consumption using mean().
avg_units = df['Units_Consumed'].mean()
print(f"a) Average Electricity Consumption: {avg_units}")

# b) Find the median electricity consumption using median().
median_units = df['Units_Consumed'].median()
print(f"b) Median Electricity Consumption: {median_units}")

# c) Identify the maximum and minimum electricity consumption using max() and min().
max_units = df['Units_Consumed'].max()
min_units = df['Units_Consumed'].min()
print(f"c) Maximum Electricity Consumption: {max_units}")
print(f"   Minimum Electricity Consumption: {min_units}")

# d) Calculate the total electricity units consumed by all consumers using sum().
total_units = df['Units_Consumed'].sum()
print(f"d) Total Electricity Units Consumed: {total_units}")

# e) Calculate the average and total EB bill amount using appropriate statistical functions.
avg_bill = df['Bill_Amount'].mean()
total_bill = df['Bill_Amount'].sum()
print(f"e) Average EB Bill Amount: {avg_bill}")
print(f"   Total EB Bill Amount: {total_bill}")