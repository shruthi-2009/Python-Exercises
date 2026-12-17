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

# a) Identify the missing values in the DataFrame using isnull().
print("a) Missing values mask (True where missing):")
print(df.isnull())
print("-" * 50)

# b) Count the number of missing values in each column using isnull().sum().
print("b) Count of missing values in each column:")
print(df.isnull().sum())
print("-" * 50)

# c) Replace the missing values in the Units_Consumed column with the average electricity consumption using fillna().
avg_units = df['Units_Consumed'].mean()
df['Units_Consumed'] = df['Units_Consumed'].fillna(avg_units)

# d) Fill the missing values in the Bill_Amount column using forward filling with ffill().
df['Bill_Amount'] = df['Bill_Amount'].ffill()

# e) Remove duplicate consumer records using drop_duplicates().
df = df.drop_duplicates()

print("Final Cleaned DataFrame:")
print(df)